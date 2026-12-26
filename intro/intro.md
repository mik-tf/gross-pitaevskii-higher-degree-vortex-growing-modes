---
title: 'In how many ways can a triple whirlpool fall apart? An introduction to a computer-assisted proof'
description: "An introduction, almost without equations, to a computer-assisted proof that counts the growing disturbances of the vortices of degree two, three and four of the Gross-Pitaevskii equation."
author: "Michaël Perreault"
date: "2026-12-26"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
monofont: "Latin Modern Mono"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "In how many ways can a triple whirlpool fall apart?"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

**Abstract.** A whirlpool in a superfluid has a strength that is a whole number. Whirlpools of strength two or more are expected to break up, and each one can start to do so in several ways. This introduction explains, almost without equations, a proof that counts those ways in the standard model of a superfluid on an unbounded plane: exactly one for strength two, three for strength three and six for strength four. One of the six grows so slowly that it is easier to prove that it exists than to see it. The text accompanies the research paper *Spectral instability and the exact number of growing modes of Gross-Pitaevskii vortices of degree two, three and four*.

**Keywords.** superfluid; quantized vortex; instability; computer-assisted proof; interval arithmetic; introductory text.

*Version 1.0.1, 2026-12-26. DOI: [10.5281/zenodo.25643728](https://doi.org/10.5281/zenodo.25643728). CC BY 4.0.*

# Whirlpools with a number {#sec.whirlpools .unnumbered}

Water going down a drain can turn at any speed. In a superfluid, such as liquid helium close to absolute zero or a cloud of very cold atoms, this is not so. The whole fluid is described by one wave, and the wave has to match itself after a trip around the whirlpool. It may turn once on the way, or twice, or three times, but not two and a half times.

This whole number is the **degree** of the whirlpool, which physicists call a **quantized vortex**. In the middle of a vortex there is a hole where the fluid is missing. The higher the degree, the wider the hole.

The equation used here is the Gross-Pitaevskii equation, the standard simple model of such a fluid. In it there is one perfectly round vortex of each degree. The question is what happens to the round vortex when it is disturbed a little.

# Many ways to lose shape {#sec.shapes .unnumbered}

A hole can be squeezed into an oval. It can also be pushed towards a triangle, a square, and so on. These are disturbances with two-fold, three-fold and four-fold symmetry. For a round vortex they do not mix, at least while they are small, so each symmetry can be studied by itself.

![The edge of the hole of a vortex, pushed out of shape with two-fold, three-fold and four-fold symmetry. The dashed circle is the undisturbed edge. The picture is an illustration and not a simulation.](figures/shapes.png){width=92%}

<!-- audio-description
Three outlines side by side. The first is an oval, the second a rounded triangle, the third a rounded square. Each is drawn over the same dashed circle.
-->

A vortex of degree three costs more energy than three vortices of degree one far apart, so there is a reason for it to break up. Earlier work computed these energy-lowering counts unconditionally for degrees two and three and conditionally for degree four [DLMWY, Rens]: in the counting used here there is one for degree two, three for degree three and six for degree four.

This does not settle what happens in time. The fluid has no friction and its energy stays constant, so the vortex cannot just roll downhill. A spinning top shows the difficulty. It could lower its energy by falling over in any direction, and its spin keeps it standing. Could the rotation of the vortex, in the same manner, protect it against some of the disturbances that lower its energy?

# Tones that grow {#sec.tones .unnumbered}

When a bell is struck, it answers with a few tones, each with a pitch, and each dies away at its own rate. A disturbed vortex also has tones. Some of them do not fade but grow, and one growing tone is enough to make the round vortex unstable: the smallest disturbance containing it gets larger, up to the point where the approximation for small disturbances stops being valid.

Mathematicians put both properties into a single number $\omega$ with two parts, the pitch and the growth rate. To find the growing tones is to find the values of $\omega$ with a positive growth rate for which the equations have a solution that dies out far from the vortex.

# What the paper proves {#sec.result .unnumbered}

**The theorem.** On the whole plane, the vortex of degree two has exactly one growing tone, the vortex of degree three has exactly three, and the vortex of degree four has exactly six. (Turning a pattern around the centre gives the same tone again and is not counted twice.)

These are the same numbers as for the energy. Rotation protects the vortex against none of these disturbances: every way to lower the energy comes with a tone that grows.

The six tones of degree four are spread over the symmetries in an uneven way. There is one each with two-, three-, five- and six-fold symmetry, and there are two with four-fold symmetry.

For nine of the ten tones, the paper also gives the pitch and the growth rate, with proved error bounds of less than one part in a million of the unit used.

![Pitch and growth rate of the ten growing tones. Each step on the vertical axis is a factor of one hundred. The open circle is the tone whose existence is proved and whose position is only computed.](figures/rates.png){width=88%}

<!-- audio-description
A chart with pitch across and growth rate upwards. One blue point belongs to degree two, three red points to degree three and six gold points to degree four. The highest points have growth rates of about two thousandths. The lowest, an open circle, is at about three millionths of a millionth.
-->

The growth is slow. In the natural unit of time of the model, the fastest tone in the picture needs about $400$ units to grow by the factor $2.7$. The slowest needs about $300$ billion. A computer simulation would hardly tell that tone from one that does not grow. The proof finds it by counting: exactly one growing tone must exist with six-fold symmetry, whether or not anyone can see it.

# How the proof works {#sec.proof .unnumbered}

The first half is a count. A general principle relates the number of ways to lower the energy to the number of growing tones. The two numbers are equal, provided that no tone of a certain exceptional kind exists, one that neither grows nor fades and has zero or negative energy. The paper shows by hand that such a tone could only have a pitch in a short range, and then excludes that range.

The second half is a search for the individual tones. For every candidate $\omega$ one can compute a number, called the **Evans function**, that is zero exactly when $\omega$ is a growing tone. If $\omega$ is moved once around a small circle and the Evans function winds once around zero, there is exactly one tone inside the circle.

Both halves need a computer, and a computer rounds its numbers. The program therefore never works with a single rounded number. It keeps a lower and an upper bound for everything and always rounds the bounds outwards, so that the true value stays between them. The plane has no edge, which a computer cannot handle directly. The part far from the vortex is treated with pencil and paper, and the result is passed to the program with its own error bound.

Programs can contain mistakes. A second program, written differently and working with forty digits, arrives at the same values. Seventeen copies of the first program were also damaged on purpose, and the checks noticed every one. No independent mathematician has checked the proof so far.

# What is not claimed {#sec.limits .unnumbered}

The theorem is about small disturbances. It does not follow the vortex until it has broken into pieces. It is about an ideal fluid on an endless plane. Real vortices live in containers and traps, where waves can return from the edge and change the picture; there, vortices of degree two have been seen to split [SSV]. Vortices of degree five and more are left open.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google) and Grok (xAI) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

M. Perreault, *Spectral instability and the exact number of growing modes of Gross-Pitaevskii vortices of degree two, three and four*, 2026. The paper, the programs and their output are in the same folder as this text. An earlier paper located the growing tone of degree two [Per26].

# References {#sec.references .unnumbered}

[DLMWY] M. del Pino, Y. Liu, M. Musso, J. Wei, W. Yang, *Nondegeneracy and Morse index of Ginzburg-Landau vortices*, 2026. https://arxiv.org/abs/2608.04976

[Per26] M. Perreault, *Spectral instability of the degree-two vortex of the Gross-Pitaevskii equation on the plane*, 2026. https://doi.org/10.5281/zenodo.25619370

[Rens] D. Rens, *Computer-assisted Morse indices of nonmagnetic Ginzburg-Landau vortices of degrees four through eight*, 2026. https://arxiv.org/abs/2612.04434

[SSV] Y. Shin, M. Saba, M. Vengalattore, T. A. Pasquini, C. Sanner, A. E. Leanhardt, M. Prentiss, D. E. Pritchard, W. Ketterle, *Dynamical instability of a doubly quantized vortex in a Bose-Einstein condensate*, Phys. Rev. Lett. 93 (2004), 160406, [arXiv:cond-mat/0407045](https://arxiv.org/abs/cond-mat/0407045).
