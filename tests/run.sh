timeout ${T:-500} python3 -u "$@" </dev/null 2>&1 | grep --line-buffered -vE 'useProgram|agent-proxy|LOG Failed|accounts|llowed|README|If a host|gstatic|connect_rej|^- |^Use the'
