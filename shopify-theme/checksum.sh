for f in "$@"; do printf '%s ' "$f"; awk 'BEGIN{for(i=1;i<256;i++)o[sprintf("%c",i)]=i}{n=length($0);for(i=1;i<=n;i++)s=(s*33+o[substr($0,i,1)])%999983;s=(s*33+10)%999983}END{print s, NR}' "$f"; done
