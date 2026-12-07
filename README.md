# Checksum Check

Calculate a file's SHA-256 or compare it with a checksum from a trusted source. Requires Python 3.10 or later and uses only the standard library. Files are read in chunks without modification.

```sh
python checksum_check.py download.zip
python checksum_check.py download.zip --expected PASTE_THE_64_HEX_DIGIT_CHECKSUM_HERE
```

The calculated checksum is printed to standard output. Exit status 0 means calculation succeeded or the checksum matched, 1 means a mismatch, and 2 means invalid arguments or an unreadable file. The expected checksum is case-insensitive.
