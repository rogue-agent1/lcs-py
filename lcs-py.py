#!/usr/bin/env python3
"""Longest common subsequence."""
import argparse
def lcs(a,b):
    m,n=len(a),len(b); dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(1,m+1):
        for j in range(1,n+1):
            dp[i][j]=dp[i-1][j-1]+1 if a[i-1]==b[j-1] else max(dp[i-1][j],dp[i][j-1])
    seq=[]; i,j=m,n
    while i and j:
        if a[i-1]==b[j-1]: seq.append(a[i-1]); i-=1; j-=1
        elif dp[i-1][j]>dp[i][j-1]: i-=1
        else: j-=1
    return "".join(reversed(seq))
def main():
    p=argparse.ArgumentParser(); p.add_argument("a"); p.add_argument("b")
    p.add_argument("--words",action="store_true")
    a=p.parse_args()
    if a.words: print(lcs(a.a.split(),a.b.split()))
    else: result=lcs(a.a,a.b); print(f"LCS ({len(result)}): {result}")
if __name__=="__main__": main()
