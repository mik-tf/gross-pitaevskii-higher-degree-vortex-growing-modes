---
title: "Spectral instability and the exact number of growing modes of Gross-Pitaevskii vortices of degree two, three and four"
author: "Michaël Perreault"
description: "A computer-assisted proof that the vortices of degree 2, 3 and 4 of the Gross-Pitaevskii equation on the whole plane have exactly 1, 3 and 6 growing modes, with certified locations for nine of the ten."
date: "2026-12-26"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
monofont: "Latin Modern Mono"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Growing modes of vortices of degree two, three and four"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We count all growing modes of the Gross-Pitaevskii equation on the whole plane, linearized about its vortices of degree $d=2,3,4$. Their number is exactly $1$, $3$ and $6$, that is $d(d-1)/2$, with algebraic multiplicity and over all angular channels. For $d=3$ there is one in each of the channels $m=2,3,4$. For $d=4$ the channels $m=2,\dots,6$ carry $1,1,2,1,1$. Every negative direction of the energy therefore becomes a mode that grows exponentially. We enclose nine of the ten modes in explicit discs. For $d=3$ the fastest is the quadrupole mode $m=2$, with frequency $0.2870033+0.0021888\,i$. The proof combines an index count in a Pontryagin space, which reduces the problem to a Morse index and to the absence of real eigenvalues of nonpositive energy, with interval arithmetic for the profile, its algebraic tail and the Evans function.

**Keywords.** Gross-Pitaevskii equation, multiply quantized vortex, spectral instability, Krein signature, Evans function, computer-assisted proof.

*Version 1.0.1, 2026-12-26. DOI: [10.5281/zenodo.25643728](https://doi.org/10.5281/zenodo.25643728). CC BY 4.0; the accompanying code is MIT-licensed.*

# Introduction {#sec.intro}

The Gross-Pitaevskii equation on the plane, in units where the density at infinity is one, is
$$i\,\partial_t\psi=-\Delta\psi+(|\psi|^2-1)\psi,\qquad \psi:\mathbb R\times\mathbb R^2\to\mathbb C. \tag{1.1}$$
For every integer $d\ge1$ it has a stationary vortex $\psi_d=f(r)e^{id\theta}$ of degree $d$, where
$$f''+\frac{f'}{r}-\frac{d^2}{r^2}f+(1-f^2)f=0,\qquad f(0)=0,\qquad f(\infty)=1. \tag{1.2}$$
There is exactly one positive solution, and it satisfies $0<f<1$ and $f'>0$; see Hervé and Hervé [HH] and Chen, Elliott and Qi [CEQ].

A vortex with $d\ge2$ quanta of circulation has more energy than $d$ separate vortices. This does not decide whether it is dynamically unstable. Equation (1.1) conserves its energy, and a direction in which the energy decreases need not lead to exponential growth: it can also produce a real eigenvalue of negative energy, which is an oscillation. For degree two, linear instability of the double vortex was proved by Jonsson, Ovchinnikov, Sigal and Ting [JOST], and Perreault [Per26] proved that there is one growing mode in one disc of its quadrupole channel. That result left open whether there are other growing modes, for $d=2$ as well, and it said nothing about higher degrees. Here we answer the counting question completely for $d=2,3,4$.

Write a perturbation in the angular channel $m\in\mathbb Z$ as
$$\psi=e^{id\theta}\left(f+u(r)e^{im\theta-i\omega t}+\overline{v(r)}\,e^{-im\theta+i\bar\omega t}\right). \tag{1.3}$$
A *growing mode* is an eigenvalue $\omega$ with $\mathrm{Im}\,\omega>0$ of the linearized system (2.1) below, with $(u,v)$ square integrable. The channels $m$ and $-m$ describe the same perturbations, so we take $m\ge0$.

```{=latex}
\begin{theorem}\label{thm.count}
Let $d\in\{2,3,4\}$ and $m\ge0$. The number $N(d,m)$ of growing modes of the degree-$d$ vortex in the channel $m$, counted with algebraic multiplicity, is
\begin{align*}
d=2:&\quad N=1\ \text{for } m=2,\\
d=3:&\quad N=1\ \text{for } m=2,3,4,\\
d=4:&\quad N=1,1,2,1,1\ \text{for } m=2,3,4,5,6,
\end{align*}
and $N=0$ in every other channel. The total is $1$, $3$ and $6$. Outside the real line the spectrum of the linearized operator on $L^2(\mathbb R^2;\mathbb C^2)$ consists of exactly $4$, $12$ and $24$ eigenvalues, counted with algebraic multiplicity.
\end{theorem}
```

<!-- statement
id: thm-count
label: PROVED
certificate: logs/certifier_output.txt
-->

```{=latex}
\begin{theorem}\label{thm.discs}
Each of the nine closed discs in Table 1 contains exactly one growing mode of the stated degree and channel. It is a simple eigenvalue.
\end{theorem}
```

<!-- statement
id: thm-discs
label: PROVED
certificate: logs/certifier_output.txt
-->

The nine enclosing discs are listed in Table 1; every center lies in the open first quadrant.

| $d$ | $m$ | $\mathrm{Re}\,\omega_*$ | $\mathrm{Im}\,\omega_*$ | radius |
|:--:|:--:|:--------------|:--------------|:--------|
| 2 | 2 | $0.4393965926$ | $2.4280462\cdot10^{-3}$ | $8.26\cdot10^{-8}$ |
| 3 | 2 | $0.2870033121$ | $2.1887993\cdot10^{-3}$ | $8.32\cdot10^{-8}$ |
| 3 | 3 | $0.6646779009$ | $5.6796267\cdot10^{-4}$ | $3.54\cdot10^{-7}$ |
| 3 | 4 | $0.24600176170$ | $4.54555\cdot10^{-7}$ | $5.1\cdot10^{-10}$ |
| 4 | 2 | $0.2137818958$ | $1.8340209\cdot10^{-3}$ | $3.55\cdot10^{-7}$ |
| 4 | 3 | $0.4994643510$ | $7.6927993\cdot10^{-4}$ | $2.40\cdot10^{-7}$ |
| 4 | 4 | $0.7805957448$ | $1.1775245\cdot10^{-4}$ | $1.12\cdot10^{-7}$ |
| 4 | 4 | $0.1320732627$ | $6.4233\cdot10^{-8}$ | $1.14\cdot10^{-8}$ |
| 4 | 5 | $0.4856410647$ | $1.32641\cdot10^{-6}$ | $4.3\cdot10^{-9}$ |

: Certified discs. The centers here are rounded and the radii are rounded up to allow for it. The exact binary64 centers and radii are in the log.

Combining Theorems \ref{thm.count} and \ref{thm.discs} gives the following consequences.

```{=latex}
\begin{corollary}\label{cor.complete}
(i) For $d=2$ and $d=3$ every nonreal eigenvalue of the linearized operator is one of the numbers $\pm\omega_*$, $\pm\overline{\omega_*}$ with $\omega_*$ in the first four rows of Table 1.
(ii) For $d=3$ the channel $m=2$ contains the fastest growing mode, and its rate lies in $[0.0021887,\,0.0021889]$.
(iii) For $d=4$ the only growing mode not located by Table 1 is the single one in the channel $m=6$.
\end{corollary}
```

<!-- statement
id: cor-complete
label: PROVED
certificate: logs/certifier_output.txt
-->

A complex eigenvalue with its conjugate direction gives two real dimensions of exponential growth. The real dimension of the unstable space is therefore $2$, $6$ and $12$. These are the Morse indices of the static Ginzburg-Landau energy at the same vortices. For $d=2,3$ they were found by del Pino, Liu, Musso, Wei and Yang [DLMWY] and for $d=4$ conditionally (modulo stated analytic inputs) by Rens [Rens]. We do not claim the indices as new. Our program recomputes them independently, because the proof needs them in a particular form. What is new is the dynamical statement: none of the negative directions is stabilized by rotation. A priori each of them could have given a real eigenvalue of negative energy instead of a growing mode.

The $m=6$ mode of the degree-four vortex shows why a count is useful. Its growth rate is about $3.3\cdot10^{-12}$ according to nonrigorous computation. No attempt is made here to separate such an eigenvalue from the real axis directly. Its existence follows from the index.

![The profiles $f$ of degree two, three and four. The core widens with the degree. All three profiles approach one algebraically, as $1-d^2/(2r^2)$.](figures/profile.png){width=88%}

<!-- audio-description
Three increasing curves from zero to one against the radius from zero to fourteen. The curve of degree two rises first, then degree three, then degree four.
-->

The method has two parts. Section \ref{sec.count} contains a general criterion, valid for every degree. If the quadratic form of a channel has a trivial kernel and no real eigenvalue has nonpositive energy, then the number of growing modes equals the number of negative squares of the form. The proof uses Pontryagin's theorem on invariant subspaces. Such eigenvalues can only lie in $[-9/8,9/8]$. The remaining sections check the two hypotheses by computer in the nine channels where the form is not positive. This takes a profile with rigorous tail (Section \ref{sec.profile}), an index count by conjugate points (Section \ref{sec.index}), and an Evans function built from exact solutions at infinity (Section \ref{sec.jost}).

# The linearized operator {#sec.linear}

Put $\Delta_\ell=\partial_r^2+r^{-1}\partial_r-\ell^2r^{-2}$. Inserting (1.3) in (1.1) and keeping linear terms gives
$$\begin{aligned}\omega u&=(-\Delta_{d+m}+2f^2-1)u+f^2v,\\-\omega v&=(-\Delta_{d-m}+2f^2-1)v+f^2u.\end{aligned} \tag{2.1}$$
We write this as $\omega w=\sigma_3L_mw$ with $w=(u,v)$, $\sigma_3=\mathrm{diag}(1,-1)$ and
$$L_m=\begin{pmatrix}-\Delta_{d+m}+2f^2-1&f^2\\f^2&-\Delta_{d-m}+2f^2-1\end{pmatrix}. \tag{2.2}$$
The operator $L_m$ is self-adjoint on $L^2(r\,dr;\mathbb C^2)$, with quadratic form
$$q(w)=\int_0^\infty\left(|u'|^2+|v'|^2+\tfrac{(d+m)^2}{r^2}|u|^2+\tfrac{(d-m)^2}{r^2}|v|^2+(f^2-1)(|u|^2+|v|^2)+f^2|u+v|^2\right)r\,dr. \tag{2.3}$$
We call $q(w)$ the energy of $w$. The direct sum of the channels is an operator $\sigma_3L$ on $L^2(\mathbb R^2;\mathbb C^2)$.

*Symmetries.* The coefficients are real, so the spectrum in each channel is invariant under conjugation. Exchanging $u$ and $v$ maps the pair $(m,\omega)$ to $(-m,-\omega)$. So a growing mode $\omega_*$ in the channel $m>0$ gives the four nonreal eigenvalues $\pm\omega_*,\pm\overline{\omega_*}$, of which $\omega_*$ and $-\overline{\omega_*}$ lie in the upper half plane. They belong to the same real perturbations (1.3).

```{=latex}
\begin{lemma}\label{lem.ess}
For every $d\ge1$ the spectrum of $\sigma_3L$ outside $\mathbb R$ consists of isolated eigenvalues of finite algebraic multiplicity.
\end{lemma}
\begin{proof}
Undo the rotation by setting $\tilde u=e^{i(d+m)\theta}u$ and $\tilde v=e^{i(m-d)\theta}v$. This is a unitary map, and $L$ becomes $H_0+B$, where
\[
H_0=\begin{pmatrix}-\Delta&0\\0&-\Delta\end{pmatrix}+\begin{pmatrix}1&e^{2id\theta}\\e^{-2id\theta}&1\end{pmatrix}\ge0
\]
and $B$ is $f^2-1$ times a bounded matrix. Since $f^2-1\to0$ at infinity, $B$ is relatively compact.

We show that $\sigma_3H_0-\omega$ is invertible when $\mathrm{Im}\,\omega\ne0$. Suppose $\|x_n\|=1$ and $\sigma_3H_0x_n-\omega x_n\to0$. Then $H_0x_n-\omega\sigma_3x_n\to0$. Pairing with $x_n$ and taking the imaginary part gives $\langle\sigma_3x_n,x_n\rangle\to0$, and then $H_0^{1/2}x_n\to0$. The operator $\sigma_3H_0\sigma_3-H_0$ is bounded, so $H_0^{1/2}\sigma_3x_n$ is bounded. Pairing the original relation with $x_n$ gives
\[
\omega=\lim\langle\sigma_3H_0x_n,x_n\rangle=\lim\langle H_0^{1/2}x_n,H_0^{1/2}\sigma_3x_n\rangle=0,
\]
a contradiction. So $\sigma_3H_0-\omega$ is bounded below. Its adjoint is $H_0\sigma_3-\bar\omega=\sigma_3(\sigma_3H_0-\bar\omega)\sigma_3$, which is bounded below for the same reason. Hence $\sigma_3H_0-\omega$ is invertible. The operator $\sigma_3L-\omega$ is a relatively compact perturbation of it, and it is invertible for $|\mathrm{Im}\,\omega|$ large because $\sigma_3L$ is a self-adjoint operator plus a bounded one. The analytic Fredholm theorem gives the claim.
\end{proof}
```

<!-- statement
id: lem-ess
label: PROVED
-->

Here the self-adjoint operator is $\mathrm{diag}(-\Delta,\Delta)$. A root vector of a nonreal eigenvalue splits into its channels, so it is enough to study (2.1) for each $m$.

# The number of growing modes {#sec.count}

Fix $d\ge1$ and $m\ge1$. Let $\mathcal H$ be the completion of the smooth pairs with compact support in $(0,\infty)$ under
$$\|w\|_{\mathcal H}^2=\int_0^\infty\left(|w'|^2+\tfrac{(d+m)^2}{r^2}|u|^2+\tfrac{(d-m)^2}{r^2}|v|^2+\frac{|w|^2}{(1+r)^2}+|u+v|^2\right)r\,dr. \tag{3.1}$$
Let $n(L_m)$ be the largest dimension of a subspace of $\mathcal H$ on which $q$ is negative definite. We say that $L_m$ has trivial kernel if $q(w,\cdot)=0$ with $w\in\mathcal H$ implies $w=0$. The vectors in $\mathcal H$ need not be square integrable, which matters because solutions of $L_mw=0$ decay only like powers of $r$.

```{=latex}
\begin{theorem}\label{thm.index}
Let $d\ge1$, $m\ge1$, and suppose that
\begin{enumerate}
\item[(a)] $L_m$ has trivial kernel, and
\item[(b)] $q(w)>0$ for every eigenfunction $w\in\mathcal H$ of (2.1) with real eigenvalue $\omega\ne0$, $|\omega|\le9/8$.
\end{enumerate}
Then the number of growing modes in the channel $m$, counted with algebraic multiplicity, is equal to $n(L_m)$. If $q\ge0$ on $\mathcal H$, there is no growing mode, and neither (a) nor (b) is needed.
\end{theorem}
```

<!-- statement
id: thm-index
label: PROVED
-->

The proof of Theorem \ref{thm.index} takes four steps.

**Step 1: the form.** Put $u=s+p$ and $v=-s+p$. Then
$$q(w)=2\int_0^\infty\left(|s'|^2+|p'|^2+\tfrac{d^2+m^2}{r^2}(|s|^2+|p|^2)+\tfrac{4dm}{r^2}\mathrm{Re}(s\bar p)+(f^2-1)|s|^2+(3f^2-1)|p|^2\right)r\,dr. \tag{3.2}$$
Since $f^2=1-d^2r^{-2}+O(r^{-4})$, the coefficient of $|s|^2$ is $m^2r^{-2}+O(r^{-4})$ and that of $|p|^2$ tends to $2$. For $r$ larger than some $R$ the potential is therefore at least $c(r^{-2}|s|^2+|p|^2)$ with $c>0$. So $q$ is an equivalent norm squared on $\mathcal H$, minus a bounded potential with support in $r\le R$. The subtracted term is compact on $\mathcal H$ by Rellich's theorem. Under (a) the form $q$ is then nondegenerate with finitely many negative squares, and $(\mathcal H,q)$ is a Pontryagin space with $n=n(L_m)$ negative squares.

**Step 2: the group.** On $L^2$ the operator $A=\sigma_3L_m$ is self-adjoint plus bounded, so it generates a group $e^{-itA}$ that preserves the domain $D$ of the Laplacians. For $w,y\in D$ we have $q(Aw,y)=\langle\sigma_3L_mw,L_my\rangle=q(w,Ay)$, so the group preserves $q$. By Step 1, and since the functionals $\ell_\phi(w)=\langle w,\phi\rangle_{L^2}$ with $\phi$ smooth and compactly supported in $(0,\infty)$ are dense in the dual of $\mathcal H$, there are finitely many $\phi_j$ with
$$\|w\|_{\mathcal H}^2\le C\Big(q(w)+\sum_j|\langle w,\phi_j\rangle|^2\Big). \tag{3.3}$$
Along the group $\frac{d}{dt}\langle w,\phi_j\rangle=-i\langle w,L_m\sigma_3\phi_j\rangle$, which is bounded by $C\|w\|_{\mathcal H}$. Grönwall's inequality and (3.3) bound $e^{-itA}$ on $D$ in the norm of $\mathcal H$, uniformly for bounded $t$. As $D$ is dense in $\mathcal H$, the group extends to a strongly continuous group of $q$-unitary operators. Its generator, again written $A$, is self-adjoint in the Pontryagin space.

**Step 3: eigenvectors.** Let $w\in\mathcal H$ solve (2.1) with $\omega\neq0$. By Section \ref{sec.jost} the solutions at infinity have four characteristic exponents $\pm ik,\pm K$, with $k^2=\sqrt{1+\omega^2}-1$ and $K^2=\sqrt{1+\omega^2}+1$. If $\omega$ is not real, one of $\pm ik$ gives decay, one gives growth, and $w$ decays exponentially; the same holds for root vectors, by induction and variation of constants. If $\omega\ne0$ is real, the solutions with exponents $\pm ik$ behave like $r^{-1/2}e^{\pm ikr}(1,\omega-\sqrt{1+\omega^2})$, and for them $u+v$ is proportional to $1+\omega-\sqrt{1+\omega^2}\ne0$. Since $|u+v|^2r$ is integrable for $w\in\mathcal H$, no combination of them can occur, and $w$ again decays exponentially. In all these cases $w\in L^2$, and conversely an $L^2$ root vector lies in $D\subset\mathcal H$. So the nonreal eigenvalues and their algebraic multiplicities are the same in $L^2$ and in $\mathcal H$.

If $\omega$ is real and nonzero with $q(w)\le0$, then $|\omega|\le9/8$. Indeed $q(w)=\omega(\|u\|^2-\|v\|^2)$. For $\omega>0$ this gives $\|u\|\le\|v\|$, and pairing the second equation of (2.1) with $v$ gives
$$-\omega\|v\|^2\ge-\|v\|^2+\int f^2(2|v|^2-|u||v|)\,r\,dr\ge-\|v\|^2-\tfrac18\|u\|^2\ge-\tfrac98\|v\|^2. \tag{3.4}$$
For $\omega<0$ use the first equation in the same way. So under (a) and (b) *no* real eigenvalue has an eigenvector in $\mathcal H$ with $q(w)\le0$. (An eigenvector for $\omega=0$ would be in the kernel.)

**Step 4: the count.** By Pontryagin's theorem [Pon], [IKL], [Bog, Ch. IX], $A$ has an invariant subspace $N$ in its domain, of dimension $n$, on which $q\le0$ and on which the spectrum of $A$ lies in $\mathrm{Im}\,\omega\ge0$. A real eigenvalue of $A|_N$ would have an eigenvector with $q\le0$, which was excluded. So $N$ is contained in the sum $G_+$ of the root subspaces with $\mathrm{Im}\,\omega>0$, and $n\le\dim G_+$. On the other hand, root subspaces for $\omega$ and $\omega'$ are $q$-orthogonal unless $\omega'=\bar\omega$. So $q$ vanishes on $G_+$, and a subspace on which a nondegenerate form with $n$ negative squares vanishes has dimension at most $n$. Hence $\dim G_+=n$.

If $q\ge0$ and $w$ is a growing mode, then $q(w)=0$ because $\omega q(w)=q(Aw,w)=q(w,Aw)=\bar\omega q(w)$. By the Cauchy-Schwarz inequality $q(w,\cdot)=0$, so $L_mw=0$ and $\omega=0$, a contradiction. This proves Theorem \ref{thm.index}.

The same relation between indices is contained in the general index theorem of Lin and Zeng [LZ], where the number of negative squares is a sum of contributions from nonreal eigenvalues, real ones of nonpositive energy, and the kernel. We gave the short argument above because it shows exactly which hypotheses the computer must check.

*Remark.* Theorem \ref{thm.index} makes no statement about positive-energy eigenvalues inside the essential spectrum. For $|\omega|\le9/8$ our computation excludes all real nonzero eigenvalues in the channels it treats. For larger $|\omega|$ they are not excluded, and they do not affect the count.

# The index of each channel {#sec.index}

## Channels treated by hand {#sec.hand}

```{=latex}
\begin{lemma}\label{lem.hand}
Let $d\ge1$. There is no growing mode in the channels $m=0$, $m=1$ and $m\ge2d$.
\end{lemma}
\begin{proof}
Because $f>0$ solves $(-\Delta_d+f^2-1)f=0$, the operator $-\Delta_d+f^2-1$ is nonnegative: for $w=f\phi$ its form is $\int f^2|\phi'|^2r\,dr$.

\emph{Case $m\ge2d$.} By this inequality applied to $u$ and to $v$,
\[
q(w)\ge\int_0^\infty\left(\frac{m(m+2d)}{r^2}|u|^2+\frac{m(m-2d)}{r^2}|v|^2+f^2|u+v|^2\right)r\,dr\ge0,
\]
and Theorem \ref{thm.index} applies.

\emph{Case $m=0$.} The form splits into those of $-\Delta_d+f^2-1$ in $u-v$ and of $-\Delta_d+3f^2-1$ in $u+v$, each with factor $1/2$. Both are nonnegative. For a growing mode $q(w)=0$ as before, so $w$ is annihilated by the nonnegative operator $L_0$ and $\omega=0$, a contradiction.

\emph{Case $m=1$.} The derivatives of the vortex along the plane give the solution $u_0=f'-df/r$, $v_0=f'+df/r$ of $L_1w=0$. Clearly $v_0>0$. Moreover $(r^{2d+1}(r^{-d}f)')'=-r^{d+1}(1-f^2)f<0$, so $r^{-d}f$ decreases and $u_0<0$. Put $\phi_1=-u_0>0$, $\phi_2=v_0>0$, and $w=(-\phi_1a,\phi_2b)$. The equations for $\phi_1$ and $\phi_2$ and an integration by parts (Picone's identity) give, for $a,b$ smooth with compact support in $(0,\infty)$,
\[
q(w)=\int_0^\infty\left(\phi_1^2|a'|^2+\phi_2^2|b'|^2+f^2\phi_1\phi_2|a-b|^2\right)r\,dr\ge0 .
\]
By density $q\ge0$ on $\mathcal H$, and Theorem \ref{thm.index} applies.
\end{proof}
```

<!-- statement
id: lem-hand
label: PROVED
-->

## Conjugate points {#sec.conjugate}

For $2\le m\le2d-1$ the index is counted by the matrix version of Sturm's oscillation theorem. Let $S(r)$ be the $2\times2$ matrix whose columns are the vectors $\sqrt r\,(s,p)$ of two independent solutions of $L_mw=0$ that are regular at the origin. Zeros of $\det S$ are the conjugate points.

```{=latex}
\begin{lemma}\label{lem.conj}
Let $R_1>0$. Suppose that $\det S(R_1)\ne0$, that the symmetric matrix $W=S'S^{-1}(R_1)-\frac1{2R_1}$ is positive definite, and that the potential matrix in (3.2) is nonnegative for $r\ge R_1$. Then $L_m$ has trivial kernel, and $n(L_m)$ is the number of zeros of $\det S$ in $(0,R_1)$, counted with the dimension of the kernel of $S$.
\end{lemma}
\begin{proof}
Let $w\in\mathcal H$. On $(0,R_1)$ write $w=y+w_0$, where $y$ is the regular solution with $y(R_1)=w(R_1)$ and $w_0(R_1)=0$. The mixed term $q_{(0,R_1)}(y,w_0)$ vanishes after an integration by parts. The term $q_{(0,R_1)}(y,y)$ is $2R_1$ times the form of $W$ at the vector $(s,p)(R_1)$. So
\[
q(w)=q_{(0,R_1)}(w_0)+2R_1\langle W(s,p)(R_1),(s,p)(R_1)\rangle+q_{(R_1,\infty)}(w),
\]
and the last two terms are nonnegative. If their sum is zero, then $w(R_1)=0$, and $w=0$ on $(R_1,\infty)$ because $q_{(R_1,\infty)}(w)\ge2\int_{R_1}^\infty(|s'|^2+|p'|^2)r\,dr$. So $w\mapsto w_0$ is injective on every subspace where $q<0$, and $q(w_0)\le q(w)$. Hence $n(L_m)$ is at most the index of the Dirichlet problem on $(0,R_1)$. Extension by zero gives the reverse inequality. The Dirichlet index is the number of conjugate points by the Morse index theorem. If $w$ is in the kernel of $L_m$, then on $(0,R_1)$ it is a regular solution, so $w_0=0$, and $q(w)=0$ forces $w=0$.
\end{proof}
```

<!-- statement
id: lem-conj
label: PROVED
-->

There is no conjugate point in $(0,1/2]$, since $L_m\ge-\Delta-1$ there and the first Dirichlet eigenvalue of $-\Delta$ on a disc of radius $1/2$ is larger than $23$. On $[1/2,R_1]$ with $R_1=14$ the program carries an enclosure of the $2\times2$ minors of the solution matrix, in the coordinates $(s,s',p,p')$. The minor $\pi_{02}=\det S$ is shown to be nonzero except on short intervals. On each of those it changes sign, and its derivative $\pi_{12}+\pi_{03}$ is shown to have one sign, so there is exactly one zero, and it is simple. The matrix $W$ is read off from
$$S'S^{-1}=\frac1{\pi_{02}}\begin{pmatrix}\pi_{12}&\pi_{01}\\-\pi_{23}&\pi_{03}\end{pmatrix}. \tag{4.1}$$
For the exterior potential the tail bound of Section \ref{sec.profile} gives $f^2\ge1-d^2\varsigma-B\varsigma^2$ with $\varsigma=r^{-2}$, and it is enough that $(m^2-B\varsigma_1)(2-3d^2\varsigma_1-3B\varsigma_1^2)\ge4d^2m^2\varsigma_1$ at $\varsigma_1=R_1^{-2}$.

```{=latex}
\begin{lemma}\label{lem.table}
For $d=2,3,4$ and $2\le m\le2d-1$ the kernel of $L_m$ is trivial, and $n(L_m)$ is as in Table 2.
\end{lemma}
```

<!-- statement
id: lem-table
label: PROVED
certificate: logs/certifier_output.txt
-->

Table 2 records the computed index, conjugate points, boundary matrix entries and real-line margin for each of these twelve channels.

| $d$ | $m$ | $n(L_m)$ | conjugate points | diagonal of $W$ | bound $\beta$ |
|:----:|:----:|:--------:|:-----------------|:-----------------|:-------------|
| 2 | 2 | 1 | $2.52$ | $0.135,\ 1.369$ | $2.2\cdot10^{-2}$ |
| 2 | 3 | 0 | none | $0.207,\ 1.379$ | not needed |
| 3 | 2 | 1 | $4.14$ | $0.129,\ 1.349$ | $2.6\cdot10^{-2}$ |
| 3 | 3 | 1 | $2.42$ | $0.194,\ 1.358$ | $8.1\cdot10^{-3}$ |
| 3 | 4 | 1 | $4.15$ | $0.269,\ 1.371$ | $2.9\cdot10^{-4}$ |
| 3 | 5 | 0 | none | $0.341,\ 1.387$ | not needed |
| 4 | 2 | 1 | $5.67$ | $0.126,\ 1.320$ | $8.2\cdot10^{-2}$ |
| 4 | 3 | 1 | $3.87$ | $0.170,\ 1.329$ | $1.0\cdot10^{-2}$ |
| 4 | 4 | 2 | $2.41$ and $6.36$ | $0.257,\ 1.341$ | $1.5\cdot10^{-3}$ |
| 4 | 5 | 1 | $3.87$ | $0.323,\ 1.356$ | $2.6\cdot10^{-5}$ |
| 4 | 6 | 1 | $5.69$ | $0.397,\ 1.376$ | $8.3\cdot10^{-5}$ |
| 4 | 7 | 0 | none | $0.469,\ 1.399$ | not needed |

: The channels treated by computer. The conjugate points are given to two decimals. The column $\beta$ is the certified lower bound in the real-line test of Section 8.3, relative to the size of the solutions; a positive value excludes real eigenvalues in $[-9/8,9/8]$.

Figure 2 plots the determinant $\pi_{02}=\det S$ across these twelve channels.

![The function $\pi_{02}=\det S$ of the regular solutions at zero frequency, scaled to unit maximum on a logarithmic-type scale. Each zero is one negative direction of the energy. Only the channel $m=4$ of the degree-four vortex has two.](figures/index.png){width=98%}

<!-- audio-description
Three panels, one for each degree. In each panel the determinant is drawn against the radius for every channel from m equal to two up to two d minus one. The curves start positive. The curves of the channels with one negative direction cross zero once. The curve for degree four and m equal to four crosses twice. The last channel in each panel does not cross.
-->

In each degree, only the top channel $m=2d-1$ remains positive on $(0,14]$, while $m=4$ at degree four is the only channel with two zeros.

# The profile {#sec.profile}

Let $f_A$ be the solution of the equation in (1.2) with $f_A\sim Ar^d$ at the origin, and let $A_*$ be the value for which $f_A=f$.

```{=latex}
\begin{lemma}\label{lem.shoot}
Let $f_A>0$ on $(0,r_0]$. If $f_A(r_0)\ge1$, then $A>A_*$. If $0<f_A<1$ on $(0,r_0]$ and $f_A'(r_0)<0$, then $A<A_*$. If $A_1<A_*<A_2$ and $f_{A_1},f_{A_2}$ are positive on $(0,r]$, then $f_{A_1}<f<f_{A_2}$ there.
\end{lemma}
\begin{proof}
For $0<A_1<A_2$ one has $(r(f_{A_2}'f_{A_1}-f_{A_2}f_{A_1}'))'=rf_{A_1}f_{A_2}(f_{A_2}^2-f_{A_1}^2)$. Near the origin $f_{A_2}/f_{A_1}>1$. As long as both functions are positive, the right side is positive while the ratio is larger than one, so the ratio increases. This gives the last statement. Since $f<1$, a solution that reaches $1$ while positive has $A>A_*$. If $A\ge A_*$ then $f_A'/f_A\ge f'/f>0$ as long as $f_A>0$, so a solution with $f_A'(r_0)<0$ has $A<A_*$.
\end{proof}
```

<!-- statement
id: lem-shoot
label: PROVED
-->

At $r=1/2$ the program uses the power series $f_A=\sum c_nr^{2n+d}$. The recursion
$$4n(n+d)c_n=-c_{n-1}+\sum_{i+j+k=n-1-d}c_ic_jc_k \tag{5.1}$$
gives $|c_n|\le4^{-n}A$ by induction for the three values of $A$ used here, so $26$ terms with the majorant of the rest suffice. From there it integrates by Taylor steps of order $20$ with remainder. Between grid points $f_A$ stays positive: $\sqrt rf_A$ solves $z''=-(1-(d^2-\frac14)r^{-2}-f_A^2)z$, whose coefficient is below $1$, so its zeros are more than $\pi$ apart. Bisection on certified signs gives
$$\begin{aligned}A_*&\in[0.15309910285952,\ 0.15309910285956]&&(d=2),\\A_*&\in[0.026183420716787,\ 0.026183420716791]&&(d=3),\\A_*&\in[0.0033271734006774,\ 0.0033271734006811]&&(d=4).\end{aligned} \tag{5.2}$$
The profile is then enclosed on $[1/2,14]$ between $f_{A_1}$ and $f_{A_2}$, with width at most $1.6\cdot10^{-7}$, $2.0\cdot10^{-8}$ and $2.0\cdot10^{-8}$ at $r=14$.

```{=latex}
\begin{lemma}\label{lem.tail}
Let $g=1+\sum_{n=1}^9a_nr^{-2n}$ be the truncated formal solution of (1.2) at infinity, with $a_1=-d^2/2$. For all $r\ge R_1=14$,
\[
|f(r)-g(r)|\le\delta r^{-8},
\]
with $\delta=127.7$, $145.1$ and $946.4$ for $d=2,3,4$.
\end{lemma}
\begin{proof}
Write $\mathcal N(b)=b''+b'/r-d^2b/r^2+(1-b^2)b$, and let $\rho_0r^{-20}$ bound $|\mathcal N(g)|$ on $r\ge R_1$. For $b=g+\delta r^{-8}$,
\[
-\mathcal N(b)\ge\delta r^{-8}\left(3g^2-1-\frac{64-d^2}{r^2}+3g\delta r^{-8}+\delta^2r^{-16}\right)-\rho_0r^{-20}.
\]
The program checks that the right side is positive, and that $b(R_1)\ge f(R_1)$. The difference $z=f-b$ tends to zero at infinity and satisfies $z''+z'/r=(d^2r^{-2}+f^2+fb+b^2-1)z-\mathcal N(b)$. The coefficient of $z$ is positive, because $f$ is increasing with $f(R_1)>0.9$ and $b>0.9$. So $z$ has no positive maximum in $(R_1,\infty)$, and $z\le0$. The lower barrier $g-\delta r^{-8}$ is treated in the same way, with the sign of the term $3g\delta r^{-8}$ reversed.
\end{proof}
```

<!-- statement
id: lem-tail
label: PROVED
certificate: logs/certifier_output.txt
-->

The certified lower bounds for the bracket are $1.63$, $1.58$ and $1.50$. The derivative $f'$ is not needed beyond $R_1$.

# Solutions that decay at infinity {#sec.jost}

Let $Q=\sqrt{1+\omega^2}$, $k=\sqrt{Q-1}$ and $K=\sqrt{Q+1}$, with $\mathrm{Re}\,Q>0$, $\mathrm{Re}\,K>0$, and $\mathrm{Im}\,k>0$ when $\mathrm{Re}\,\omega>0$ and $\mathrm{Im}\,\omega>0$. All our discs lie in that quadrant. Put
$$\sqrt r\begin{pmatrix}u\\v\end{pmatrix}=PY,\qquad P=\begin{pmatrix}1&1\\\omega-Q&\omega+Q\end{pmatrix}. \tag{6.1}$$
Then (2.1) becomes
$$Y''=\left[\begin{pmatrix}-k^2&0\\0&K^2\end{pmatrix}+\frac{N_1}{r^2}+(f^2-1)N_2\right]Y, \tag{6.2}$$
where $N_1=P^{-1}\mathrm{diag}((d+m)^2-\frac14,(d-m)^2-\frac14)P$ and $N_2=P^{-1}\begin{pmatrix}2&1\\1&2\end{pmatrix}P$. The first component is slow and oscillates. The second is fast.

For $\lambda\in\{ik,-K\}$ there is a formal solution $e^{\lambda r}\sum_ny_nr^{-n}$ with $y_0$ the corresponding unit vector. Let $Y_a$ be its truncation after $n=18$, computed with the truncated tail series of $f$. Suppose on $r\ge R$ that the matrix $V=N_1r^{-2}+(f^2-1)N_2$ has row-sum norm at most $\mathsf qr^{-2}$, and that the residual of $Y_a$, including the error $\delta r^{-8}$ of the profile, is at most $\mathsf s|e^{\lambda r}|r^{-8}$. Put $\gamma=\mathrm{Re}\,K-\mathrm{Im}\,k-8/R$ and $\kappa=1/\mathrm{Re}\,K+1/\gamma$.

```{=latex}
\begin{lemma}\label{lem.jost}
Assume $\gamma>0$ and let $C_j$, $C_j'$ be the constants
\begin{center}
\renewcommand{\arraystretch}{1.2}
\begin{tabular}{lcc}
solution, component & $C$ & $C'$\\\hline
slow, slow & $1/(7R|k|)$ & $1/(7R)$\\
slow, fast & $\kappa/(2|K|R^2)$ & $\kappa/(2R^2)$\\
fast, fast & $1/(7R|K|)$ & $1/(7R)$\\
fast, slow & $1/(|k|(\mathrm{Re}K-\mathrm{Im}k)R^2)$ & $1/((\mathrm{Re}K-\mathrm{Im}k)R^2)$
\end{tabular}
\end{center}
Let $a$ be the larger of the two constants $C$ of a solution, and suppose $\vartheta=a\mathsf q<1$. Then (6.2) has an exact solution $Y=Y_a+e$ on $[R,\infty)$ with
\[
|e_j|\le C_jG|e^{\lambda r}|r^{-6},\qquad|e_j'|\le C_j'G|e^{\lambda r}|r^{-6},\qquad G=\mathsf s+\frac{\mathsf q\,a\,\mathsf s}{1-\vartheta}.
\]
It depends analytically on $\omega$.
\end{lemma}
\begin{proof}
The error solves $e''=\mathrm{diag}(-k^2,K^2)e+S$ with $S=Ve+\text{residual}$, and $|S|\le G|e^{\lambda r}|r^{-8}$ is to be propagated. For the component with the same rate $\mu=\lambda$ take $e_j=\int_r^\infty\mu^{-1}\sinh(\mu(t-r))S_j(t)\,dt$. The kernel times $|e^{\lambda t}|$ is at most $|\mu|^{-1}|e^{\lambda r}|$, and $\int_r^\infty t^{-8}dt=r^{-7}/7\le r^{-6}/(7R)$. For the slow component of the fast solution take $\int_r^\infty k^{-1}\sin(k(t-r))S_1dt$, where the integrand decays at the rate $\mathrm{Re}\,K-\mathrm{Im}\,k$. For the fast component of the slow solution take
\[
e_2=-\frac1{2K}\left(\int_R^re^{-K(r-t)}S_2\,dt+\int_r^\infty e^{-K(t-r)}S_2\,dt\right).
\]
In the first integral $|e^{\lambda t}|t^{-8}\le|e^{\lambda r}|r^{-8}e^{(\mathrm{Im}k+8/R)(r-t)}$, which gives $1/\gamma$. The second gives $1/\mathrm{Re}\,K$. These formulas define an affine map with contraction constant $\vartheta$ in the norm $\sup|e||e^{-\lambda r}|r^6$. Its fixed point has the stated bounds. The map is analytic in $\omega$ and the convergence is uniform.
\end{proof}
```

<!-- statement
id: lem-jost
label: PROVED
certificate: logs/certifier_output.txt
-->

For real $\omega$ only the fast solution is used. Its slow component then has the constants $\Gamma^{-2}R^{-2}$ and $\Gamma^{-1}R^{-2}$, with $\Gamma$ a positive lower bound for $\mathrm{Re}\,K-|k|$. This follows from $|k^{-1}\sin(k(t-r))|\le(t-r)e^{|\mathrm{Im}k|(t-r)}$ and $\int_0^\infty te^{-\Gamma t}dt=\Gamma^{-2}$. It is uniform through $\omega=0$, where $k=0$.

# The Evans function {#sec.evans}

At the origin, (2.1) has two independent regular solutions, with leading terms $(r^{d+m},0)$ and $(0,r^{|d-m|})$, given by convergent power series in $r^2$. There are no logarithms, because $f^2=O(r^{2d})$ and $2d\ge|(d+m)-|d-m||$. For $|\omega|\le9/8$ and $r\leq 1/2$ all coefficients relative to the leading power have modulus at most one, so truncation errors are explicit.

Let $\Lambda(\omega)$ be the exterior product of the two decaying solutions of Lemma \ref{lem.jost}, and $M(\omega)$ that of the two regular solutions, both in the coordinates $(U,U',V,V')$ with $(U,V)=\sqrt r(u,v)$. The Evans function is
$$E(\omega)=M(\omega)\wedge\Lambda(\omega)\big|_{r=R_1}. \tag{7.1}$$
It is analytic in each disc. It vanishes exactly at the eigenvalues, and the order of a zero is the algebraic multiplicity. We need less than the last statement. By Theorem \ref{thm.index} the algebraic multiplicities in a channel add up to $n(L_m)$. If the discs in a channel contain $n(L_m)$ different zeros, each of them is a simple eigenvalue and there are no others.

```{=latex}
\begin{lemma}\label{lem.rouche}
Let $\zeta=(\omega-\omega_0)/\rho$, and let $D(\zeta)=\sum_{j=0}^8D_j\zeta^j+e(\zeta)$ with $|e|\le\epsilon$ on $|\zeta|\le1$ be a representation of $E$ up to a positive constant factor. If
\[
|D_1|>|D_0|+\sum_{j\ge2}|D_j|+\epsilon,
\]
then $E$ has exactly one zero in $|\omega-\omega_0|<\rho$. If $|\zeta_0|<1$, this zero $\zeta_*$ satisfies
\[
|\zeta_*-\zeta_0|\le\frac{|\sum_jD_j\zeta_0^j|+\epsilon}{|D_1|-\sum_{j\ge2}j|D_j|}
\]
when the denominator is positive.
\end{lemma}
\begin{proof}
The first statement is Rouché's theorem for $D$ and $D_1\zeta$. For the second, let $p$ be the polynomial part. Then $|p(\zeta_*)|\le\epsilon$, and on the unit disc $|p(\zeta_0)-p(\zeta_*)|\ge(|D_1|-\sum_{j\ge2}j|D_j|)|\zeta_0-\zeta_*|$.
\end{proof}
```

<!-- statement
id: lem-rouche
label: PROVED
-->

For real $\omega\ne0$, Step 3 of Section \ref{sec.count} shows that an eigenfunction in $\mathcal H$ is a multiple of the fast solution $Y_{\mathrm{fast}}$ at infinity and is regular at the origin. So
$$M(\omega)\wedge Y_{\mathrm{fast}}(\omega)\ne0\quad\text{for }\omega\in[-\tfrac98,\tfrac98] \tag{7.2}$$
excludes all of them. The left side is a $3$-form with four components. They have no common zero in general, so the test can succeed on the whole interval by interval arithmetic alone, and it does not matter that the interval lies inside the essential spectrum.

# The computation {#sec.computation}

## Arithmetic {#sec.arith}

The program `code/gp_highdeg_evans_cert.c` is one C99 file without libraries. It uses binary64 addition, multiplication and division in SSE2. The rounding mode is set to upward by one `ldmxcsr` instruction, lower bounds are computed as negated upper bounds, and a self-test checks the rounding before the work starts. Square roots are found by Newton iteration and then verified by multiplication. The compiler flags are

```
gcc -std=c99 -msse2 -mfpmath=sse -mno-avx -mno-fma -ffp-contract=off
    -frounding-math -fno-fast-math -fno-builtin -Wall -O2
```

The build script disassembles the program and counts forbidden instructions: there are no fused multiply-adds, hardware square roots, x87 instructions or calls to a mathematics library.

Functions of $\omega$ are Taylor models: polynomials of degree $8$ in $\zeta$ with complex floating-point coefficients, and one bound $e$ for the error on $|\zeta|\le1$. If $\nu(a)$ bounds the sum of the moduli of the coefficients, the error of a product is at most
$$\nu(a)e_b+\nu(b)e_a+e_ae_b+H+40\,\varepsilon\,\nu(a)\nu(b)+10^{-280},\qquad\varepsilon=2^{-52}, \tag{8.1}$$
where $H$ bounds the discarded terms of degree above $8$. In fact each real coefficient is a sum of at most $18$ products, and each product passes through at most $36$ rounded operations, whose relative effect is below $40\varepsilon$. The last term covers underflow.

## Transport {#sec.transport}

The regular solutions are carried from $1/2$ to $R_1=14$, and the decaying ones from a radius $R_\infty$ between $24$ and $100$ down to $R_1$. The six components of the exterior product are transported directly by the second compound of the transfer matrix, which avoids the loss of independence between a slow and a fast solution. Each step is a Taylor expansion of order $20$ in $r$, of length $1/32$, $1/16$ or $1/8$, for two unit vectors in each of the unknowns. If $l$ bounds the row-sum norm of the coefficient matrix on the step, a solution with data of size one is bounded there by
$$M=\frac{1+|h|}{1-|h|^2l},\qquad|y'|\le1+|h|\,l\,M, \tag{8.2}$$
and the program checks that the denominator is larger than $0.2$. The derivatives of order $20$ follow from a majorant recursion for the coefficients, and Lagrange's formula bounds the remainders. Common factors are taken out as exact powers of two. They multiply $E$ by a positive constant.

## The three parts {#sec.parts}

*Index.* For the $12$ channels $2\le m\le2d-1$ the program verifies the hypotheses of Lemma \ref{lem.conj}. Each integration step is divided into $64$ parts, and a weighted Grönwall bound controls the minors on each part. The result is Table 2.

*Real line.* For the $9$ channels $2\le m\le2d-2$ the interval $[-9/8,9/8]$ is initially partitioned into $72$ discs; any disc on which the check fails is bisected into two halves until every cell passes (for $d=4$, $m=5$, one disc is split, giving $73$ passing cells after $74$ evaluations). On each disc the four components of (7.2) are Taylor models. The real diameter is divided into $256$ pieces, and on each piece one component is bounded away from zero by its value at the midpoint, minus the error, minus a derivative bound. The smallest margins are listed as $\beta$ in Table 2.

*Discs.* For the nine modes the program computes $D(\zeta)$ and applies Lemma \ref{lem.rouche}. Table 3 gives the two sides of the Rouché inequality.

| $d$ | $m$ | center $\omega_0$ | $\rho$ | $R_\infty$ | $\lvert D_1\rvert\ge$ | other terms $\le$ |
|:-:|:-:|:--------------------------|:--------|:-:|:-----------|:-----------|
| 2 | 2 | $0.43939659+2.428\cdot10^{-3}i$ | $1.5\cdot10^{-3}$ | 30 | $0.118$ | $0.0041$ |
| 3 | 2 | $0.28700331+2.1888\cdot10^{-3}i$ | $1.5\cdot10^{-3}$ | 50 | $0.144$ | $0.0084$ |
| 3 | 3 | $0.6646779+5.6796\cdot10^{-4}i$ | $4\cdot10^{-4}$ | 40 | $0.180$ | $0.0022$ |
| 3 | 4 | $0.24600176+4.5456\cdot10^{-7}i$ | $4\cdot10^{-7}$ | 60 | $0.0089$ | $5.2\cdot10^{-5}$ |
| 4 | 2 | $0.21378189+1.834\cdot10^{-3}i$ | $1.5\cdot10^{-3}$ | 80 | $0.0713$ | $0.0065$ |
| 4 | 3 | $0.49946435+7.6928\cdot10^{-4}i$ | $6\cdot10^{-4}$ | 30 | $0.221$ | $0.0027$ |
| 4 | 4 | $0.78059574+1.1775\cdot10^{-4}i$ | $9\cdot10^{-5}$ | 24 | $0.321$ | $8.7\cdot10^{-4}$ |
| 4 | 4 | $0.1320732632+6.423\cdot10^{-8}i$ | $2\cdot10^{-8}$ | 100 | $8.17\cdot10^{-5}$ | $4.82\cdot10^{-5}$ |
| 4 | 5 | $0.48564106+1.3264\cdot10^{-6}i$ | $1.2\cdot10^{-6}$ | 50 | $0.0385$ | $3.2\cdot10^{-4}$ |

: The Rouché test. Each disc $|\omega-\omega_0|<\rho$ lies in the open first quadrant.

The $29$ jobs take about $70$ seconds on four processor cores.

## Proof of the theorems {#sec.proof}

```{=latex}
\begin{proof}[Proof of Lemma \ref{lem.table} and Theorem \ref{thm.discs}]
Lemma \ref{lem.table} is verified by the interval computation of Sections \ref{sec.arith} to \ref{sec.parts}, which checks the hypotheses of Lemma \ref{lem.conj} and computes the real-line margins $\beta$ of Table 2. Theorem \ref{thm.discs}, apart from algebraic simplicity, is Lemma \ref{lem.rouche} with Table 3.
\end{proof}

\begin{proof}[Proof of Theorem \ref{thm.count} and Corollary \ref{cor.complete}]
For Theorem \ref{thm.count}, Lemma \ref{lem.hand} covers $m=0$, $m=1$ and $m\ge2d$. For $m=2d-1$, Table 2 gives a trivial kernel and $n(L_m)=0$, so $q\ge0$ and there is no growing mode. For $2\le m\le2d-2$, Table 2 gives hypothesis (a) of Theorem \ref{thm.index}, and (7.2) gives (b), since there are no real nonzero eigenvalues at all in $[-9/8,9/8]$. So $N(d,m)=n(L_m)$. The totals are $1$, $3$, $6$. The number of nonreal eigenvalues in $L^2(\mathbb R^2;\mathbb C^2)$ is four times this, by the symmetries of Section \ref{sec.linear} and Lemma \ref{lem.ess}.

In every channel of Table 1 the discs contain as many different growing modes as the count allows, so each has algebraic multiplicity one. This completes Theorem \ref{thm.discs}. Corollary \ref{cor.complete} (i) and (iii) compare Table 1 with the count. Part (ii) follows from (i), as the other two rates for $d=3$ are below $6\cdot10^{-4}$.
\end{proof}
```

![The certified growing modes. The horizontal axis is the frequency and the vertical axis the growth rate, on a logarithmic scale. The open circle is the mode $m=6$ of degree four, whose existence and uniqueness are proved and whose position is only numerical.](figures/spectrum.png){width=92%}

<!-- audio-description
A scatter plot of ten points. Blue is degree two, red degree three, gold degree four. The labels give the channel. Growth rates range from about two times ten to the minus three for the channels m equal to two down to about three times ten to the minus twelve for the open circle.
-->

At degree four the growth rates span nearly nine orders of magnitude between $m=2$ and $m=6$.

# Checks {#sec.checks}

*Compilation.* The outputs of the program built with `-O0`, `-O2` and `-O3` are identical byte for byte. The log has SHA-256 digest beginning `3bd679456eb107c9`; the full digest is in `code/build_record.txt`. Every certified number is printed in decimal and as an exact hexadecimal binary64 value.

*Damaged programs.* The script `code/red_tests.sh` makes $17$ copies of the program, each with one error planted in it, such as a wrong centrifugal term, a missing coupling, the wrong rounding direction, a disc in the wrong place, or a tail bound that is too small. All $17$ are caught, fifteen by a failed check and two by an index that differs from the recorded one, and the script records where.

*Second program.* The script `code/crosscheck_mpmath.py` recomputes the results with $40$ digits. It shares no code with the certifier. It uses the unknowns $(u,v)$ without the change of variables (6.1), a $4\times4$ determinant instead of exterior products, a different matching radius, and a secant iteration for the eigenvalues. It is not an interval computation, so it is evidence and not part of the proof. All $25$ comparisons agree: the three amplitudes lie in the certified intervals, the conjugate points of the twelve channels of Table 2 lie just below the certified upper ends, and the nine modes of Table 1 lie in their discs, at most $0.06$ of the radius from the centre. It also finds the tenth mode, at $\omega\approx0.1518736754+3.309\cdot10^{-12}i$.

*Agreement with earlier work.* For $d=2$ the disc of Table 1 contains the value $0.439396592191828+0.002428045995372\,i$ of Perreault [Per26], which was obtained by two other interval programs. The indices of Table 2 agree with [DLMWY] and with the conditional indices of [Rens].

# Related work {#sec.related}

Aranson and Steinberg [AS] studied the stability of multiply charged vortices of (1.1) numerically and reported unstable modes. For degree two, Jonsson, Ovchinnikov, Sigal and Ting [JOST] proved linear instability of the double vortex, and Perreault [Per26] enclosed one growing mode in a disc of its quadrupole channel. Takeuchi, Kobayashi and Kasamatsu [TKK] computed the growing mode of the degree-two vortex in a uniform system. They discuss why finite-size computations are difficult, as the mode is so close to the real axis. Giacomelli and Carusotto [GC] explain such modes by an ergoregion around the vortex. The physical mechanism is the coupling of a core mode of negative energy to sound waves that leave the core. Theorem \ref{thm.count} shows that for $d\le4$ every core mode of negative energy is unstable in this way.

In a harmonic trap the spectrum is discrete. Kawaguchi and Ohmi [KO] computed complex eigenvalues of trapped multiply charged vortices, finding unstable modes for degree four across angular momenta $m=2,\dots,6$ with two modes at $m=4$, the same channel list as in Theorem \ref{thm.count}. Kollár and Pego [KP] combined the Evans function with the Krein signature in a harmonic trap, and gave a numerical count of unstable modes. On the whole plane the essential spectrum fills the real line, and the possible eigenvalues of negative energy are embedded in it. That is the reason for condition (b) and for the test (7.2).

The static problem has been studied closely. Degree one is a stable critical point, see Gravejat, Pacherie and Smets [GPS] for its orbital stability. For $d=2,3$ del Pino, Liu, Musso, Wei and Yang [DLMWY] proved nondegeneracy and found the Morse indices $2$ and $6$. For $4\le d\le8$ Rens [Rens] obtained conditional Morse indices by computer, modulo stated analytic inputs. For the magnetic Ginzburg-Landau equations and large charge, instability was proved by Guo [Guo]. Recent work on (1.1) linearized about a vortex concerns degree one, see Collot, Germain and Pacherie [CGP], Palacios and Pusateri [PP] and Lührmann, Schlag and Shahshahani [LSS].

In the literature search recorded with this paper (2026-12-25) we found no earlier proof of a count of the growing modes of (1.1) on the plane for any $d\ge2$, and no earlier proof of instability for $d=3$ or $d=4$.

# Scope {#sec.conclusion}

The results are about the linearized equation. We do not prove nonlinear instability, and we do not describe how the vortex splits. Real eigenvalues of positive energy with $|\omega|>9/8$ are not excluded. For the $m=6$ mode of degree four we have no certified position, so for $d=4$ we make no statement about which mode is fastest, although the numerical value leaves no practical doubt that it is $m=2$.

For $d\ge5$ Theorem \ref{thm.index} applies without change. The form of the answer is then conditional: if the vortex is nondegenerate and has no real eigenvalue of nonpositive energy, the number of growing modes is half its static Morse index. By [Rens], conditional on those stated analytic inputs, this would give $10$, $15$, $18$ and $24$ for $d=5,6,7,8$, so the formula $d(d-1)/2$ would fail from $d=7$ on. Neither condition (b) nor nondegeneracy is verified here for $d\ge5$, and the smallness of the slowest growth rate at $d=4$ shows that locating such modes directly would require finer resolution than is used here.

# Code and data {#sec.code .unnumbered}

The code and data are archived at https://github.com/mik-tf/gross-pitaevskii-higher-degree-vortex-growing-modes (DOI: 10.5281/zenodo.25643728).

The program, the scripts, the logs and the build record are in the `code` and `logs` directories that accompany this paper. The command `bash code/run_checks.sh first out` rebuilds the certifier three times, compares the outputs and checks them against the log. The commands with `red` and `second` in place of `first` run the damaged programs and the second program.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google) and Grok (xAI) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search, packaging and drafting.

# References {#sec.references .unnumbered}

[AS] I. Aranson, V. Steinberg, *Stability of multicharged vortices in a model of superflow*, Phys. Rev. B 53 (1996), 75-78. https://doi.org/10.1103/PhysRevB.53.75

[Bog] J. Bognár, *Indefinite Inner Product Spaces*, Ergebnisse der Mathematik und ihrer Grenzgebiete 78, Springer, 1974.

[CEQ] X. Chen, C. M. Elliott, T. Qi, *Shooting method for vortex solutions of a complex-valued Ginzburg-Landau equation*, Proc. Roy. Soc. Edinburgh Sect. A 124 (1994), 1075-1088. https://doi.org/10.1017/S0308210500030122

[CGP] C. Collot, P. Germain, E. Pacherie, *Estimates for the Gross-Pitaevskii equation linearized around a vortex*, 2025. https://arxiv.org/abs/2503.02953

[DLMWY] M. del Pino, Y. Liu, M. Musso, J. Wei, W. Yang, *Nondegeneracy and Morse index of Ginzburg-Landau vortices*, 2026. https://arxiv.org/abs/2608.04976

[GC] L. Giacomelli, I. Carusotto, *Ergoregion instabilities in rotating two-dimensional Bose-Einstein condensates: new perspectives on the stability of quantized vortices*, Phys. Rev. Research 2 (2020), 033139. https://arxiv.org/abs/1905.02447

[GPS] P. Gravejat, E. Pacherie, D. Smets, *On the stability of the Ginzburg-Landau vortex*, 2021. https://arxiv.org/abs/2106.02511

[Guo] Y. Guo, *Instability of symmetric vortices with large charge and coupling constant*, Comm. Pure Appl. Math. 49 (1996), 1051-1080.

[HH] Rose-Marie Hervé, Michel Hervé, *Étude qualitative des solutions réelles d'une équation différentielle liée à l'équation de Ginzburg-Landau*, Ann. Inst. H. Poincaré Anal. Non Linéaire 11 (1994), 427-440. https://doi.org/10.1016/S0294-1449(16)30182-2

[IKL] I. S. Iohvidov, M. G. Krein, H. Langer, *Introduction to the Spectral Theory of Operators in Spaces with an Indefinite Metric*, Mathematical Research 9, Akademie-Verlag, 1982.

[JOST] B. L. G. Jonsson, Yu. N. Ovchinnikov, I. M. Sigal, F. S. T. Ting, *Dynamics of breakup of multiple vortices in Gross-Pitaevskii equations of superfluids*, J. Math. Phys. 52 (2011), 093505. https://doi.org/10.1063/1.3629473

[KO] Y. Kawaguchi, T. Ohmi, *Splitting instability of a multiply charged vortex in a Bose-Einstein condensate*, Phys. Rev. A 70 (2004), 043610. https://doi.org/10.1103/PhysRevA.70.043610

[KP] R. Kollár, R. L. Pego, *Spectral stability of vortices in two-dimensional Bose-Einstein condensates via the Evans function and Krein signature*, Appl. Math. Res. Express 2012 (2012), 1-46. https://arxiv.org/abs/1103.0157

[LSS] J. Lührmann, W. Schlag, S. Shahshahani, *On the Gross-Pitaevskii evolution linearized around the degree-one vortex*, 2025. https://arxiv.org/abs/2503.07345

[LZ] Z. Lin, C. Zeng, *Instability, index theorem, and exponential trichotomy for linear Hamiltonian PDEs*, Mem. Amer. Math. Soc. 275 (2022), no. 1347. https://arxiv.org/abs/1703.04016

[Per26] M. Perreault, *Spectral instability of the degree-two vortex of the Gross-Pitaevskii equation on the plane*, 2026. https://doi.org/10.5281/zenodo.25619370

[Pon] L. S. Pontryagin, *Hermitian operators in spaces with indefinite metric*, Izv. Akad. Nauk SSSR Ser. Mat. 8 (1944), 243-280.

[PP] J. M. Palacios, F. Pusateri, *Linearized dynamic stability for vortices of Ginzburg-Landau evolutions*, 2024. https://arxiv.org/abs/2409.04393

[Rens] D. Rens, *Computer-assisted Morse indices of nonmagnetic Ginzburg-Landau vortices of degrees four through eight*, 2026. https://arxiv.org/abs/2612.04434

[TKK] H. Takeuchi, M. Kobayashi, K. Kasamatsu, *Is a doubly quantized vortex dynamically unstable in uniform superfluids?*, J. Phys. Soc. Jpn. 87 (2018), 023601. https://arxiv.org/abs/1710.10810
