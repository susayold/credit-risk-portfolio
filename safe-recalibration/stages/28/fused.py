"""Post-panel implementation. Replace rational partial sums with one integer
accumulator. The policy, grid and tie order are unchanged."""
from exact import Rational,deriv,ceilroot,Q,dot,project,lru_cache
class Fused(Rational):
    def solve(self,s):
        K=self.K;k=self.k;e=self.m-2;b=min(self.h,s);u=ceilroot(k);B=b*u
        W,op=self.ep.read();theta=ceilroot(Q(s,k))+W/k+e*b/u
        M=1<<(256*K*K*(s+1)**2).bit_length()
        w=list(self.w) if self.w is not None else [Q(M//K+int(j<M%K),M) for j in range(K)]
        tol=Q(1,ceilroot(s))
        coeff=[[] for _ in range(K)]
        for v,a,n in op:
            for j,x in enumerate(v):
                y=x.numerator*(M//x.denominator)
                coeff[j].append((y,K*a.denominator,a.numerator*(K*y+M),6*n))
        @lru_cache(maxsize=2*K)
        def partial(j,x):
            self.grad_terms+=len(op)
            z=x.numerator*(M//x.denominator)
            num=0;den=1
            for y,m0,b0,count in coeff[j]:
                if z==y:continue
                d=abs(z-y)*m0;div=(d+b0)**2
                num=num*div+den*(count if z>y else -count)*d*(d+2*b0)
                den*=div
            return self.R[j]-theta*deriv(x,K)+Q(num,den)
        while True:
            price=max(Q(),min(Q(1),1+(self.Y-self.J+dot(w,self.C))/B))
            g=[partial(j,x)+e*price*self.C[j] for j,x in enumerate(w)]
            j=max(range(K),key=g.__getitem__);gap=g[j]-dot(w,g)
            if gap<=tol:break
            w=project([deriv(x,K)+z/theta for x,z in zip(w,g)],K,M)
            self.steps+=1
        assert sum(w)==1 and min(w)>=0
        if self.trace is not None:self.trace.append((s,tuple(w),W,theta,tuple(g),gap,self.C,self.Y,self.J))
        return tuple(w)
