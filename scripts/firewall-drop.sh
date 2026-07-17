#!/bin/bash
ACTION=$1
USER=$2
IP=$3

if [ -z "$IP" ]; then
    exit 1
fi

if [ "$ACTION" = "add" ]; then
    ufw deny from $IP to any
    echo "$(date) BLOCKED: $IP" >> /var/log/cowrie-blacklist.log
elif [ "$ACTION" = "delete" ]; then
    ufw delete deny from $IP to any
fi
