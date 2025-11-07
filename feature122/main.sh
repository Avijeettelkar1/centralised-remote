#!/bin/bash
#
# Exercise 122:
# This script reads from standard input,
# counts lines where the 5th column starts with '5',
# and prints the total count.
#
awk '$5 ~ /^5/ { count++ } END { print count }'
