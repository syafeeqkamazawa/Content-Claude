#!/bin/bash
# Download the owner's Drive folder 1BQxD9kIUqZGI_2SocRxfz9OZVjDuZx-U (public links)
cd "$(dirname "$0")/.."
while read id name; do
  [ -s src/$name ] || curl -sL -o src/$name "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" < /dev/null
  echo "$name $(stat -c %s src/$name)"
done <<'L'
13MQd9_SmZBTw_rw5p242puXTxSesrpTz 20261212_112101.mp4
1ybZjilJMSDBscXEQeH6xR5P1LTY2nrLD 20261212_112132.mp4
1WkIx8uq-ac-vOMTWTYBiTiyBVGVXIVe_ tikdl.mp4
1FGIx2wyhouCof4zMRc93F-iKseR_JIHL 20261211_111145.mp4
1K0jPtE78eZV0CkKBl7AR0qvuTZs9XBmV 20261211_110737.mp4
1rQxSCCBR0XB_yxUiRyEeE01PA1PEh2kc 20261210_170205.mp4
1DL9d8Rqsm_BBQn_Clrxp9syBW6SNEcr3 20261212_181902.mp4
1lrZPNFZRrzatWuj58Efy-rs2vPZkoNik 20261211_112215.mp4
1bc1SvUu_sPlKBCZRV26L8U52C4wSYW0p 20261211_110237.mp4
L
