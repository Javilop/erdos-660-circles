# Three proof checks for the rich-circle distance bound

This note treats [the reduction to bounded angular rank](paper.tex#L185-L359), [equality in convex position](paper.tex#L805-L914) and [the sparse-coordinate theorem](paper.tex#L916-L1020). The intervening [polygon-stack argument](CASE-TABLE.md#from-a-busy-circle-to-the-polygon-stack) and [collision table](CASE-TABLE.md) supply the precise input stated at the start of Part II. Part III proves its quantitative inequality independently of the stack and uses Theorem 1 only for the final consequence.

Throughout, $d(P)$ counts distinct **positive** distances among $n$ distinct points in $\mathbb R^3$, and $M(P)$ is the maximum number on a circle of positive radius. In Parts I and II we work under [Theorem 1](paper.tex#L76-L93), with no three collinear, fixed $\varepsilon>0$ and sufficiently large $n$. We need the structural argument only for $d(P)<n/2$.

## I. From hypotheses 1 and 2 to hypothesis 3

### The incidence input

Choose a richest circle in case 1 or a richest perpendicular section of the given cylinder in case 2. Make it the horizontal unit circle at height zero. Write $A$ for its angles and $m=|A|$. The off-axis points form layers of fixed radius and height, each of size at most $m$. At most two points were on the axis. For $q=(r,u,z)$ in cylindrical coordinates the squared distance to angle $x$ is

$$
 f_q(x)=a_q-b_q\cos(x-u),\qquad a_q=1+r^2+z^2,\quad b_q=2r>0 .
$$

Let $\mathcal D$ be the squared distances including zero, so $|\mathcal D|<n/2+1$. We justify [the input to line 302](paper.tex#L200-L208). After dropping $o(n)$ points in whole layers, the retained set $Q$ satisfies

$$
\#\{(x,y,q,q')\in A^2\times Q^2:
 f_q(x)=f_{q'}(y),\ (a_q,b_q)\ne(a_{q'},b_{q'})\}=o(m^2n). \tag{1}
$$

Use [Sharir–Zahl, Theorem 1.3, p. 5](https://arxiv.org/pdf/1604.07877#page=5). For $v$ points and $H$ distinct bounded-degree real plane curves in a fixed algebraic family of dimension $s$, with no shared irreducible components, their bound for any fixed $\eta>0$ is

$$
 I\ll_\eta v^{2s/(5s-4)}H^{(5s-6)/(5s-4)+\eta}
              +v^{2/3}H^{2/3}+v+H .
$$

**Thinning in case 1** ([lines 210–245](paper.tex#L210-L245)). Call layers of size at most $n^{5/11}$ small. Two directions $u,v$ distinct modulo $\pi$ make the map $x\mapsto(f_q(x),f_{q'}(x))$ an invertible affine image of the unit circle. Each resulting ellipse contains $m$ distinct points of $\mathcal D^2$. Its centre gives the two $a$'s, and its shape matrix has diagonal $b_q^2,b_{q'}^2$ and off-diagonal $b_qb_{q'}\cos(u-v)$. The positive $b$'s are therefore fixed. Each $(a,b)$ allows at most two layers, because only the sign of the height is undetermined. With both layers small there are at most $2\cdot2\cdot n^{5/11}\cdot2$ ordered pairs per ellipse.

The shape matrix is determined by the ellipse since the squared half-width in each direction is its quadratic form there. Distinct nondegenerate ellipses have no common component. Use conics, $s=5$, $v=O(n^2)$. If $H\gg n^{17/11}$ such ellipses existed along a subsequence, dividing the incidence bound by $H$ and using $H\le n^2$ would give

$$
 m\ll_\eta n^{186/231+2\eta}+n^{9/11}+n^{5/11}+1,
$$

impossible for $m\ge n^{9/11+\varepsilon}$ and small $\eta$. Thus only $o(n^2)$ ordered pairs of small-layer points have distinct directions modulo $\pi$. If there were $\gg n$ small-layer points, summing squares of the direction-class sizes would force one class of size $\gg n$, and one of its two actual directions would still have $\gg n$ points. Pair those with all but at most two reference points. Now the first direction is fixed, so the same data leave only bounded multiplicity. This gives $\gg nm$ ellipses, again impossible. Remove the small layers. There are at most $n^{6/11}$ retained layers. In case 2 take $Q=P$.

**Angular incidences** ([lines 247–298](paper.tex#L247-L298)). A pair counted in (1) gives a curve

$$
\cos(y-v)=\alpha+\beta\cos(x-u),\qquad
\alpha=(a_{q'}-a_q)/b_{q'},\quad \beta=b_q/b_{q'}>0,
\quad(\alpha,\beta)\ne(0,1).
$$

Rotate away from the pole of the half-angle chart on $A$. Clearing the two denominators in that chart maps the span of $1,\cos x,\sin x,\cos y,\sin y$ injectively into polynomials of bounded degree. This gives projective dimension four. In case 2 the squared norms of the two coefficient pairs are equal, one nontrivial quadratic constraint, giving dimension three.

To check the component condition use $X=e^{ix},Y=e^{iy}$ and put $H(X)=2\alpha+\beta(\mu X+\mu^{-1}X^{-1})$, $|\mu|=1$. The equation is $\lambda Y+\lambda^{-1}Y^{-1}=H(X)$ with $|\lambda|=1$. The two factors of $H^2-4$ have disjoint zeros in $\mathbb C^*$. Their zeros could both be double only if $(\alpha-1)^2=(\alpha+1)^2=\beta^2$, which forces the excluded pair. The discriminant thus has a simple zero, and the quadratic in $Y$ is irreducible over $\mathbb C(X)$. Its leading coefficient is constant after clearing $Y^{-1}$. The change to half-angle coordinates is birational. At either cleared pole $t=\pm i$ the shifted-cosine numerator $(1-t^2)\cos u+2t\sin u$ is $2e^{\pm iu}\ne0$, and likewise in the other variable. Hence no boundary component was introduced. Distinct nonproportional equations have no shared component. Curves with no real incidences may be ignored.

Isolated real solutions cause no difficulty. Unless the interval $[\alpha-\beta,\alpha+\beta]$ meets $[-1,1]$ in positive length, there are at most constantly many solutions per ordered pair of points. These contribute $O(n^2)=o(m^2n)$ directly. Otherwise there is a real arc, so coincident real curves have proportional irreducible equations. Normalizing the second coefficient pair to length one recovers the parameters up to simultaneous reversal of the two directions and sign change of $\alpha$. In case 1 each orientation and first layer fixes $q$ and the parameters and direction of $q'$, leaving at most two choices. In case 2 each direction meets at most two points along its generator. Thus multiplicity is $O(n^{6/11})$ and $O(1)$ respectively.

For multiplicities in $[w,2w)$ there are at most $n^2/w$ curves. Use $v=m^2$ and multiply by $2w$. In case 1, $s=4$ gives

$$
\ll_\eta mn^{7/4+2\eta}w^{1/8}
  +m^{4/3}n^{4/3}w^{1/3}+m^2w+n^2 .
$$

After division by $m^2n$ the first two exponents of $n$ are at most $2\eta-\varepsilon$ and $-1/33-2\varepsilon/3$. In case 2, $s=3$ gives first term $O_\eta(m^{12/11}n^{18/11+2\eta})$, hence exponent at most $2\eta-10\varepsilon/11$ after division. The second exponent is at most $-2/15-2\varepsilon/3$. The last two ratios $w/n,n/m^2$ save powers in both cases. Choose $0<\eta<\min(1/200,\varepsilon/4)$ and sum over $O(\log n)$ classes. This proves (1).

### Energy, walks and rank

Write $B_i$ for the angles of the retained layer $i$. At [lines 302–310](paper.tex#L302-L310), count equalities in $A\times Q$ by Cauchy–Schwarz. There are at least $(m|Q|)^2/|\mathcal D|\ge(2-o(1))m^2n$. Remove (1). Within one parameter and squared value there are at most two layers and at most two angular differences per layer. Squaring the sum of those at most four multiplicities costs a factor of four. Thus

$$
4\sum_i E(A,B_i)\ge(2-o(1))m^2n,\quad
E(A,B)=\sum_d r_{A-B}(d)^2 .
$$

As $\sum_i|B_i|=|Q|\le n$, some $B$ has $E(A,B)\ge0.49m^2|B|$. Each difference has multiplicity at most $|B|$, whence $E(A,B)\le m|B|^2$ and $0.49m\le |B|\le m$.

For [lines 312–335](paper.tex#L312-L335), use the bipartite graph of pairs with difference of multiplicity at least $m/5$. It has at most $5|B|\le5m$ labels. The other pairs contribute at most $m^2|B|/5$ to the energy, so at least $0.29m|B|$ edges remain. Put $\delta=1/4$. For a uniform vertex of $B$ let $X$ be its neighborhood. Let $T$ count ordered pairs in $X^2$ with fewer than $\delta^2|B|/100$ common neighbors. Then $\mathbb E|X|\ge\delta m$ and $\mathbb ET\le\delta^2m^2/100$. Some choice satisfies

$$
 |X|-\frac{50T}{\delta m}\ge\delta m/2,
 \qquad T\le \delta m|X|/50\le |X|^2/25.
$$

Delete vertices with more than $|X|/4$ bad partners, losing at most $4|X|/25$. For each ordered pair left in $U$, at least $|X|/2$ middle vertices in the original $X$ are good for both endpoints. For each such middle vertex choose a common neighbor on either side independently. This gives $\gg m^3$ walks, allowing repetitions. With labels oriented from $A$ to $B$ the difference of the endpoints is $d_1-d_2+d_3-d_4$. The initial vertex and the four labels reconstruct the walk. Choosing one endpoint pair per difference gives disjoint sets of label sequences, so $|U-U|\ll (5m)^4/m^3=O(m)$.

At [lines 337–359](paper.tex#L337-L359), translate $U$ to contain zero. Quotient its finitely generated group by torsion to obtain $\mathbb Z^\ell$. Write $T$ for the image and $T_b$ for positions with at least $b$ preimages. For a projected difference in $T_b-T$, fixing one lift of the subtrahend gives at least $b$ distinct lifts of the difference. Since these difference sets are nested, summing the fibre sizes gives

$$
 |U-U|\ge\sum_{b\ge1}|T_b-T|,\qquad
 \sum_{b\ge1}|T_b|=|U|.
$$

For nonempty $T_b$ of affine dimension $j\ge\ell/2$ and $j\ge4$, the [Freiman–Heppes–Uhrin inequality, recorded by Mudgal, p. 1](https://arxiv.org/pdf/2007.11526#page=1) gives

$$
 |T_b-T_b|\ge (j+1)|T_b|-j(j+1)/2\ge(\ell+1)|T_b|/4,
$$

using $|T_b|\ge j+1$. For $\ell/2\le j\le3$ the needed last bound follows from $2|T_b|-1$ by ordering with a generic linear functional. If $j<\ell/2$, the image of $T$ modulo the real span of $T_b-T_b$ spans dimension $\ell-j$, so at least $\ell-j+1$ translates of $T_b$ in $T_b-T$ are disjoint. This gives the same bound. Summing proves $(\ell+1)|U|\le4|U-U|$. Thus the angular rank is bounded by an absolute integer, with no bound on torsion needed. Once this rank bound is fixed, $|U|\gg m$ eventually exceeds its required constant times $\sqrt n$ in both cases. Apply hypothesis 3 with this extracted absolute rank bound and its own fixed threshold.

## II. Equality for convex polyhedra

### The input from the stack and table

Suppose $P$ is in convex position and $d(P)=n/2-6$. Use [the spectrum and lower count](paper.tex#L579-L604) and [the equality rows](paper.tex#L758-L803). There are $L$ off-axis layers of unit radius and step $h>0$, each in a regular $s$-gon, with at most two axial points. Write $e=0$ for alignment and $e=1$ for the half-step twist. The actual off-axis squared spectrum, including zero, is

$$
\bigcup_{j=0}^{L-1}\mathcal D_j,\qquad
\mathcal D_j=\{j^2h^2+2-z-z^{-1}:z\in e^{\pi i e j/s}\mu_s\},
$$

where $\mu_s$ denotes the $s$th roots of unity. Set $W=\sum_j(|\mathcal D_j|-s/2)$ and $T=\sum_{k<j}|\mathcal D_j\cap\mathcal D_k|$. The table gives $T-W\le4$. Hence

$$
d(P)\ge|\bigcup_j\mathcal D_j|-1
\ge Ls/2+W-T-1\ge n/2-6 .
$$

Every inequality must be sharp. Thus $n=Ls+2$, all polygons are full, and **every** axial distance squared belongs to the displayed union. The axis segment between the extreme layer centres is in the convex hull of the polygons. An axial vertex must lie strictly outside it, and two on the same side would make the nearer one nonextreme. There is one on each side.

Only the two six-collision rows survive. They give $60\mid s$ and, with $\varphi=(1+\sqrt5)/2$,

$$
\lambda\in\{1,\varphi,\varphi-1\},\qquad
\lambda=h^2\ \ (L=2,e=0),\qquad
\lambda=4h^2\ \ (L=3,4,\ e=1).
$$

These are units in the real cyclotomic field since $\varphi(\varphi-1)=1$ and both are integral. The field contains $\varphi=2\cos(\pi/5)$ because $60\mid s$.

### Why the twist fails

Follow [lines 823–851](paper.tex#L823-L851). Put the bottom layer at zero and the lower apex at $-u$, $u>0$. Choose $0\le j_i<L$ and $c_i=2-z_i-z_i^{-1}$ for its distance to layer $i$, with $z_i\in e^{\pi i j_i/s}\mu_s$. Thus

$$
1+(u+ih)^2=j_i^2h^2+c_i.
$$

For any three consecutive indices relabelled $0,1,2$ their second difference is

$$
(2-j_0^2+2j_1^2-j_2^2)\lambda/4=c_0-2c_1+c_2 .
$$

Dividing by the unit $\lambda$ makes the rational coefficient an algebraic integer, hence an integer. Squares modulo four are 0 or 1. If the middle index is even both outer indices must be odd, and conversely. The automorphism of $\mathbb Q(\mu_{2s})$ raising a primitive root to the power $1+s$ exists since $s$ is even. It fixes $\mu_s$ pointwise and fixes $\lambda$. It negates $c_i-2$ exactly on odd gaps. In an even–odd–even triple the equation forces the middle $c_i=2$. Trace zero would require $z_i=\pm i$, both in $\mu_s$ since $4\mid s$, impossible in the odd coset.

Four alternating positions always contain the forbidden triple. For three positions we must have $j_0=j_2=1$. The same automorphism gives $c_0+c_2=4$. Averaging the two endpoint equations gives $1+(u+h)^2+h^2=h^2+2$, hence $u+h=1$. The top equation now gives $c_2-2=2h$ and $(c_2-2)^2=\lambda$. For $\lambda=1$ the automorphism cannot negate the rational number $1$. For either irrational unit, an embedding sends $\lambda$ to a negative number, while every conjugate of $c_2-2$ is real. This excludes the twist.

### Where the two apices must lie

Use [lines 853–900](paper.tex#L853-L900). Write $D=\{2-z-z^{-1}:z\in\mu_s\}$. In the aligned case, the distance in height from one apex to the nearer layer is $xh$ with $x>0$. We have

$$
1+\lambda x^2,\quad 1+\lambda(x+1)^2\in D\cup(D+\lambda).
$$

Subtracting gives $\lambda(2x+1)$ in the real cyclotomic field, so $x$ belongs to that field. Since $\lambda$ is a unit, $x^2$ is integral, hence so are $x$ and $w=\lambda x(x+1)$.

Under any embedding write $t=\sigma(x)$ and $a=\sigma(\lambda)$. The image of $D$ is $D\subset[0,4]$. If $a>0$, both $|t|$ and $|t+1|$ are at most $M=\sqrt{1+3/a}$. On $[-M,M-1]$, the product $t(t+1)$ ranges between $-1/4$ and $M(M-1)$. Consequently

$$
-a/4\le\sigma(w)\le a+3-\sqrt{a^2+3a}<13/6.
$$

The strict inequality reduces to $a>25/48$ by squaring, true even for the smallest positive possibility $\varphi-1$. If $a=-b<0$, the lower endpoint $-b$ gives instead $M=\sqrt{1+1/b}$. Multiplication by $-b$ reverses the bounds, giving

$$
-1<-(b+1-\sqrt{b^2+b})\le\sigma(w)\le b/4<1/2.
$$

Thus every conjugate of $w-1$ belongs to $(-2,7/6)$. A root of $Z^2-(w-1)Z+1$ is an algebraic integer all of whose conjugates have modulus one. Its powers have bounded degrees and bounded integral minimal-polynomial coefficients by the elementary symmetric functions. Only finitely many powers are therefore distinct, so the root is a root of unity. If its order is $d$, one conjugate of $w-1$ is $2\cos(2\pi/d)$. This exceeds $7/6$ for $d\ge7$. Indeed at $d=7$ it is the positive root of $X^3+X^2-2X-1$, which is negative at $7/6$, by summing the seventh roots. Listing $d=1,\ldots,6$ and keeping $w>0$ and the conjugate bounds leaves $w\in\{1,\varphi,2\}$.

* If $\lambda=1$, the conjugate $1-\varphi<-1/4$ excludes $w=\varphi$. Thus each height $x,y$ is $\varphi-1$ or $1$. The mutual squared distance $(1+x+y)^2\le5$ forces both to be $\varphi-1$.
* For either irrational $\lambda$, its negative conjugate excludes $w=1,2$. When $\lambda=\varphi-1$, use $b=\varphi$ in the negative bound. Since $\sqrt{\varphi^2+\varphi}>2$, that lower bound exceeds $1-\varphi$, excluding $w=\varphi$ too.
* For $\lambda=\varphi$ the remaining $w=\varphi$ gives $x=y=\varphi-1$. The axial squared distance $5\varphi$ exceeds $4+\varphi$, impossible.

For [attainment](paper.tex#L902-L914), take two full aligned layers a unit apart and axial heights $1-\varphi,\varphi$. The apices are exposed by height. A radial functional with a slight vertical tilt exposes each polygon vertex. Each of $D$ and $D+1$ has size $s/2+1$. The [six trace pairs for difference one](paper.tex#L780-L803) occur because $60\mid s$. The collision bound gives exactly six common values. The apex-to-layer squared distances $3-\varphi,2+\varphi$ are in $D$ by the regular pentagon, and the axial value $5$ is in $D+1$. Removing zero leaves $s-5=n/2-6$ distances for every positive multiple $s$ of 60.

## III. Sparse multiplicative coordinates

Here $n\ge2$ and each of the three coordinate functions is a sum of at most $k$ terms $c_i u_i$ with coefficients fixed across points and slots $u_i\in\Gamma\cup\{0\}$. The common subgroup $\Gamma\le\mathbb C^*$ has torsion-free rank at most $r$. We prove [Theorem 3](paper.tex#L106-L127) without collinearity assumptions for the numerical bound.

### Removing degenerate pairs with controlled losses

Choose one representation per point. Keep the largest class with the same zero slots, losing a factor at most $2^{3k}$. The retained parameters in $\Gamma^b$, $b\le3k$, map injectively to their points. On the whole parameter group take the real part of each expression, so the map always has real coordinates.

At every stage use the retained set $S$, a base $u\in S$, and the group $H$ generated by the ratios of elements of $S$. Use parameters $x\in u^{-1}S$ and write $F(x)$ for the point at $ux$. Expanding on **all** of $H\times H$ gives

$$
 Q(x,y)=\|F(x)-F(y)\|^2
       =\sum_{\nu=1}^t a_\nu\chi_\nu(x)\psi_\nu(y).
$$

Real parts introduce conjugates, which are still multiplicative functions. Each coordinate difference has at most $4k$ terms, hence at most $48k^2$ raw products in the three squares. Merge equal product characters on $H\times H$ and remove zero coefficients. Every tuple of characters or ratios is the image of a homomorphism from $H\times H$, of rank at most $2br$. Conjugation therefore costs no extra rank.

Use [Evertse–Schlickewei–Schmidt, Theorem 1.1, pp. 807–808](https://arxiv.org/pdf/math/0409604#page=2). In a multiplicative subgroup of $(\mathbb C^*)^d$ of rank $\ell$, a linear equation with nonzero coefficients and right side one has at most $\exp((6d)^{3d}(\ell+1))$ solutions with no nonempty vanishing subsum on the left. Here $d=O_k(1)$. A single-term equation also has at most one solution.

If $|S|\le3$ stop. Otherwise $Q$ is nonzero somewhere. Call a pair degenerate if some nonempty subsum vanishes. For such a pair take a minimal vanishing part and divide by the negative of one term. The ratios of characters form a nondegenerate solution, since any zero subsum among the other terms contradicts minimality. Counting all choices of part and positions costs only a factor depending on $k$. Each degenerate pair therefore satisfies one of at most $B=\exp(O_k(1+r))$ equations

$$
 (\chi_i/\chi_j)(x)(\psi_i/\psi_j)(y)=c.
$$

At least one ratio is nontrivial on $H$ because the merged product characters are distinct. If a quarter of the ordered pairs are degenerate, one such equation holds on a fraction at least $1/(4B)$. Fix the other variable by averaging. Retain the parameters where the nontrivial ratio is constant. The new group of ratios is inside its kernel.

The decreasing integer in [lines 953–962](paper.tex#L953-L962) counts distinct restrictions to $H$ of the **original single-variable monomials** on either side, before merging. The selected nontrivial ratio identifies two previously distinct restrictions. No previous identification can split on a subgroup. Changing $u$ only multiplies raw coefficients by constants. This proves termination after $O_k(1)$ steps, even if a kernel has finite index and leaves the rank unchanged.

Thus $|S|\ge n\exp(-O_k(1+r))$. If $|S|\le3$, then $n\le\exp(O_k(1+r))$ and $d(P)\ge1$ suffices after enlarging the constant. Otherwise fewer than a quarter of pairs are degenerate, and the diagonal accounts for at most a quarter. At least $|S|^2/2$ off-diagonal nondegenerate ordered pairs remain. For each fixed positive squared distance, divide the equation for $Q$ by that value. The same unit-equation bound permits at most $\exp(O_k(1+r))$ tuples of product characters. To count pairs we must still bound the size of one tuple fibre.

### Why one tuple gives only circle-sized multiplicity

Fix a pair $(x_0,y_0)$ realizing the tuple. Let $K$ be the common kernel in $H\times H$ of its product characters. Every pair in the fibre has the form $(ax_0,by_0)$ for $(a,b)\in K$. For every $x,y\in H$,

$$
 Q(ax,by)=Q(x,y),\qquad F(ax)=F(bx).
$$

The second identity uses $y=x$ and the real Euclidean norm. Substituting it back shows that $F(x)\mapsto F(ax)$ preserves all distances, even when two parameters outside the retained set have equal image. This map is well defined, invertible by $a^{-1}$, and acts on both members of the chosen pair. These transformations commute. They extend uniquely to commuting affine isometries of the affine span of $F(H)$, by extending an affine basis using preservation of its Gram matrix. Distances to that basis determine every other image in the span.

For one transformation write $p\mapsto Op+v$ in orthonormal affine coordinates. Projection onto $\ker(I-O)$ sends the $j$th iterate of any point to its initial projection plus $j$ times the projected $v$. But each coordinate of $F(a^jx_0)$, including after this projection, is a finite linear combination of exponentials $\lambda^j$ with $\lambda\ne0$, allowing a constant. A first difference removes every base one. The resulting sequence cannot be a nonzero constant, by Vandermonde independence after grouping equal bases and adjoining the base one. Thus $v$ projects to zero, so $v\in\operatorname{im}(I-O)$ and the transformation has a fixed point.

Every finite subfamily has a common fixed point by induction. Its common fixed affine subspace is invariant under the next commuting isometry, and projecting a fixed point of that isometry onto the subspace gives a new common fixed point. Choose a finite subfamily minimizing the dimension of this nonempty subspace. Adding any one further isometry leaves the dimension unchanged, hence fixes the entire subspace pointwise. We may choose a common fixed origin.

The resulting abelian orthogonal group has dimension of action at most three. If every eigenvalue is real, the commuting matrices are symmetric involutions and simultaneously diagonalizable, giving at most eight images of an ordered pair. Otherwise a nonreal eigenpair of one matrix singles out its invariant real plane. Every commuting element preserves that plane, acting by a rotation since a reflection would invert the chosen rotation of angle different from $0,\pi$. The orthogonal complement allows at most two signs.

If either point has nonzero planar projection, its image lies on at most two positive-radius circles and determines the rotation. Among the retained points this gives at most $2M(P)$ choices, and at most two signs remain for the pair. If both projections vanish there are at most two images. Thus every tuple yields $O(M(P))$ retained ordered pairs. Injectivity on the retained parameters suffices. Comparing the counts proves

$$
 n^2\exp(-O_k(1+r))\le d(P)\exp(O_k(1+r))M(P),
 \qquad d(P)\ge e^{-C_k(1+r)}\,n^2/M(P).
$$

Finally if $d(P)<n/2$ and $r\le c_k\log n$, then $M(P)>2e^{-C_k}n^{1-C_kc_k}$. Choose $C_kc_k<1-9/11-1/50$. For all sufficiently large $n$ this gives hypothesis 1 with $\varepsilon=1/50$. The structural and equality conclusions follow from [Theorems 1 and 2](paper.tex#L76-L110) respectively, with their stated noncollinearity and convexity assumptions.

This is a written derivation prepared by OpenAI Codex for Javi Lopez. The repository's finite table checks cover the indicated collision counts. The geometric arguments and the three cited mathematical inputs require separate mathematical review.

## Finite checks

Run `python3 -IB check660.py` from the repository root with Python 3.10 or later. It checks three exponent calculations, 4,095 lifts, 44,648 walks, 283 twist cases, 11 apex cases, 7,381 distances among 122 vertices and 8,192 fibres. These tests are finite illustrations of individual steps. The general claims rely on the proofs above.
