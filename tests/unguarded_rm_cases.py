"""Cases for refuse-unguarded-rm.py. Usage: python3 -I tests/unguarded_rm_cases.py <hook.py>"""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('g', sys.argv[1]); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
cases = [
 ('rm -rf $DIR', 1), ('rm -rf "$DIR"/x', 1), ('rm -rf "${DIR:?}"/x', 0), ('rm -r build', 0), ('rm $F', 0),
 ('rm -rf .', 1), ('rm -rf ~', 1), ('rm -rf /', 1), ('rm -rf build/*', 0), ('rm -rf .git', 0), ('rm -f $F', 0),
 ("cat > s.sh <<'EOF'\nrm -rf $X\nEOF", 0), ("bash <<'EOF'\nrm -rf $X\nEOF", 1), ("echo 'rm -rf $X'", 0), ("bash -c 'rm -rf $X'", 1), ("ssh h 'rm -rf $X'", 1), ("echo 'rm -rf $X' | sh", 1),
 ('gh issue create -t "x" -b \'rm -r'+'f /* is allowed\'', 0), ('echo "'+'`rm -r'+'f $X`"', 1),
 ('cd x && rm -rf $T', 1), ('if a; then rm -rf $T; fi', 1), ('sudo rm -rf $T', 1),
 # issues #1 and #5, and a heredoc parse gap
 ('echo "append with <<EOF"\nrm -rf $BUILD/x', 1), ('x=$((1<<SHIFT))\nrm -rf $BUILD/x', 1),
 ('rm --recursive $DIR/foo', 1), ('rm --recursive --force "$X"', 1), ('/bin/rm -rf $X', 1),
 ('rm "$DIR" -rf', 1), ('rm ~ -rf', 1), ('rm --recursive .', 1), ('rm --force $F', 0),
 ('rm -rf /*', 1), ('rm -rf ~/*', 1), ('rm -rf ../*', 1), ('rm -rf "/"', 1), ('rm -rf "."', 1),
 ('rm -rf "~"', 1), ('rm -rf ./*', 1), ('rm -rf -- $X', 1), ('rm -rf -- -weird', 0),
 # command prefixes
 ('command rm -rf /', 1), ("command rm -rf '/'", 1), ('env rm -rf /', 1), ('nice rm -rf /', 1), ('nice -n 10 rm -rf $D', 1),
 ('time rm -rf /', 1), ('exec rm -rf /', 1), ('nohup rm -rf ~', 1), ('xargs rm -rf /', 1), ('xargs rm -rf $D', 1),
 ('\\rm -rf /', 1), ('timeout 5 rm -rf $D', 1), ('sudo -u root rm -rf $D', 1), ('doas rm -rf /', 1),
 ('env FOO=1 nohup nice rm -rf $D', 1), ('xargs -0 -I {} rm -rf {}', 0), ('find . -name x | xargs rm -rf', 0),
 ('nice make', 0), ('env FOO=1 rm -f $F', 0), ('time rm -rf build', 0),
]
wrong = [(c, v, g.check(c)) for c, v in cases if bool(g.check(c)) != bool(v)]

print('cases', len(cases), 'wrong', len(wrong))
for c, v, why in wrong: print('  want', v, repr(c), '->', why)
sys.exit(1 if wrong else 0)
