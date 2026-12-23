import sys; sys.path.insert(0,"/home/user/a/tus-gis/bin")
import proto
d=sys.argv[1]; L=list(proto.slaytlar(d)); a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 9999
print(",".join(str(x) for x in L if a<=x<=b))
