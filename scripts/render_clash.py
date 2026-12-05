#!/usr/bin/env python3
"""Render a local single-node Mihomo profile; never contacts a server."""
import argparse
import base64
import ipaddress
import json
import os
from pathlib import Path
import re
import uuid
from urllib.parse import quote, urlencode


def render(node):
    name = node['name']
    if not isinstance(name, str) or not name.strip() or name in {'PROXY', 'DIRECT', 'REJECT', 'GLOBAL'}:
        raise ValueError('name must be a nonempty, nonreserved string')
    server = str(ipaddress.IPv4Address(node['server']))
    port = node.get('port', 443)
    if type(port) is not int or not 1 <= port <= 65535:
        raise ValueError('port must be an integer in 1..65535')
    node_id = str(uuid.UUID(node['uuid']))
    public_key = node['public_key']
    if not isinstance(public_key, str) or not re.fullmatch(r'[A-Za-z0-9_-]{43}', public_key):
        raise ValueError('public_key must be an unpadded 32-byte Base64URL X25519 key')
    if len(base64.urlsafe_b64decode(public_key + '=')) != 32:
        raise ValueError('invalid X25519 public key length')
    short_id = node['short_id']
    if not isinstance(short_id, str) or not re.fullmatch(r'(?:[a-fA-F0-9]{2}){1,8}', short_id):
        raise ValueError('short_id must contain 1..8 bytes of hexadecimal')
    servername = node['servername']
    if not isinstance(servername, str) or len(servername) > 253 or not all(
        re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?', part)
        for part in servername.split('.')
    ):
        raise ValueError('servername must be a DNS hostname')
    fingerprint = node.get('fingerprint', 'chrome')
    if not isinstance(fingerprint, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', fingerprint):
        raise ValueError('invalid fingerprint')
    proxy = dict(name=name, type='vless', server=server, port=port, uuid=node_id,
                 network='tcp', tls=True, udp=True, servername=servername,
                 flow='xtls-rprx-vision')
    proxy['client-fingerprint'] = fingerprint
    proxy['reality-opts'] = {'public-key': public_key, 'short-id': short_id,
                             'support-x25519mlkem768': True}
    profile = {'proxies': [proxy],
               'proxy-groups': [{'name': 'PROXY', 'type': 'select', 'proxies': [name]}],
               'rules': ['MATCH,PROXY']}
    params = dict(type='tcp', security='reality', pbk=public_key, sid=short_id,
                  sni=servername, fp=fingerprint, flow='xtls-rprx-vision')
    uri = f'vless://{node_id}@{server}:{port}?{urlencode(params)}#{quote(name, safe="")}'
    return profile, uri


def write_new(path, content):
    # Exclusive create also rejects existing symlinks; do not replace credentials.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as stream:
        stream.write(content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--node', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--uri-output', type=Path)
    args = parser.parse_args()
    targets = [args.output] + ([args.uri_output] if args.uri_output else [])
    if len({str(p.absolute()) for p in targets}) != len(targets):
        parser.error('output paths must differ')
    for target in targets:
        if target.exists() or target.is_symlink():
            parser.error('an output already exists; choose a new output path')
    try:
        with args.node.open(encoding='utf-8') as stream:
            profile, uri = render(json.load(stream))
    except (ValueError, KeyError, TypeError):
        parser.exit(2, 'Invalid node JSON or missing fields; no output written.\n')
    write_new(args.output, json.dumps(profile, ensure_ascii=False, indent=2) + '\n')
    if args.uri_output:
        write_new(args.uri_output, uri + '\n')
    print('Local profile created (0600). Validate with Mihomo and test actual traffic.')


if __name__ == '__main__':
    main()
