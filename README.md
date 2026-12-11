# OPENAI CVE TRACKER

## Overview
Tracking vulnerabilities that credit OpenAI researchers, including OpenAI Security Research, Codex Security, and work done in collaboration with OpenAI.

**CURRENT CVE COUNT: 398**

## Distributions

<table>
  <tr>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/cvss-severity-dark.svg">
        <img alt="CVSS severity distribution" src="assets/cvss-severity.svg" width="440">
      </picture>
    </td>
    <td>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/kev-exploited-dark.svg">
        <img alt="Exploited in the wild (CISA KEV)" src="assets/kev-exploited.svg" width="440">
      </picture>
    </td>
  </tr>
</table>

## Add a Vulnerability
If you find an OpenAI credited vulnerability, please open a Pull Request.

## Considerations

This project is maintained on a best effort basis.

## The List

<!-- BEGIN_CVE_TABLE -->
| CVE | Date | Vendor | Product | CVSS | KEV | Credit |
| --- | --- | --- | --- | --- | --- | --- |
| [CVE-2026-148115](https://www.cve.org/CVERecord?id=CVE-2026-148115) | 2026-12-08 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Buffer overflow in Turbolev (crbug 587040689; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html) |
| [CVE-2026-148048](https://www.cve.org/CVERecord?id=CVE-2026-148048) | 2026-12-08 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Use after free in WebRTC (crbug 574066210; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html) |
| [CVE-2026-148033](https://www.cve.org/CVERecord?id=CVE-2026-148033) | 2026-12-08 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Type confusion in V8 (crbug 576441685; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html) |
| [CVE-2026-147984](https://www.cve.org/CVERecord?id=CVE-2026-147984) | 2026-12-08 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Out of bounds read in CSS (crbug 590287812; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop_01009249016.html) |
| [CVE-2026-147266](https://www.cve.org/CVERecord?id=CVE-2026-147266) | 2026-12-08 | MISP | MISP | 5.3 |  | Francois-Xavier Stellamans \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-147264](https://www.cve.org/CVERecord?id=CVE-2026-147264) | 2026-12-08 | MISP | MISP | 8.7 |  | OpenAI Daybreak \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-147170](https://www.cve.org/CVERecord?id=CVE-2026-147170) | 2026-12-08 | MISP | MISP | 9.4 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147168](https://www.cve.org/CVERecord?id=CVE-2026-147168) | 2026-12-08 | MISP | MISP | 5.3 |  | Francois-Xavier Stellamans \| Jeroen Pinoy \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-147012](https://www.cve.org/CVERecord?id=CVE-2026-147012) | 2026-12-08 | MISP | MISP | 7.1 |  | OpenAI Daybreak \| Iglocska \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-147011](https://www.cve.org/CVERecord?id=CVE-2026-147011) | 2026-12-08 | MISP | MISP | 7.1 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147010](https://www.cve.org/CVERecord?id=CVE-2026-147010) | 2026-12-08 | MISP | MISP | 6.9 |  | Francois-Xavier Stellamans \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-147009](https://www.cve.org/CVERecord?id=CVE-2026-147009) | 2026-12-08 | MISP | MISP | 5.3 |  | Francois-Xavier Stellamans \| Iglocska \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-147008](https://www.cve.org/CVERecord?id=CVE-2026-147008) | 2026-12-08 | MISP | MISP | 5.1 |  | OpenAI Daybreak \| Jeroen Pinoy \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-147007](https://www.cve.org/CVERecord?id=CVE-2026-147007) | 2026-12-08 | MISP | MISP | 5.3 |  | OpenAI Daybreak \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-147006](https://www.cve.org/CVERecord?id=CVE-2026-147006) | 2026-12-08 | MISP | MISP | 6.9 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147005](https://www.cve.org/CVERecord?id=CVE-2026-147005) | 2026-12-08 | MISP | MISP | 5.3 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147003](https://www.cve.org/CVERecord?id=CVE-2026-147003) | 2026-12-08 | MISP | MISP | 5.3 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147001](https://www.cve.org/CVERecord?id=CVE-2026-147001) | 2026-12-08 | MISP | MISP | 5.3 |  | iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans \| OpenAI Daybreak |
| [CVE-2026-147000](https://www.cve.org/CVERecord?id=CVE-2026-147000) | 2026-12-08 | MISP | MISP | 5.3 |  | Francois-Xavier Stellamans \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-146999](https://www.cve.org/CVERecord?id=CVE-2026-146999) | 2026-12-08 | MISP | MISP | 5.3 |  | OpenAI Daybreak \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-146998](https://www.cve.org/CVERecord?id=CVE-2026-146998) | 2026-12-08 | MISP | MISP | 10.0 |  | OpenAI Daybreak \| iglocska \| Claude Opus 5.5 \| Francois-Xavier Stellamans |
| [CVE-2026-146997](https://www.cve.org/CVERecord?id=CVE-2026-146997) | 2026-12-08 | MISP | MISP | 5.1 |  | Francois-Xavier Stellamans \| iglocska \| Claude Opus 5.5 \| OpenAI Daybreak |
| [CVE-2026-145366](https://www.cve.org/CVERecord?id=CVE-2026-145366) | 2026-12-04 | istio.io | istio | 8.2 |  |  |
| [CVE-2026-143292](https://www.cve.org/CVERecord?id=CVE-2026-143292) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143272](https://www.cve.org/CVERecord?id=CVE-2026-143272) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143234](https://www.cve.org/CVERecord?id=CVE-2026-143234) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143219](https://www.cve.org/CVERecord?id=CVE-2026-143219) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143218](https://www.cve.org/CVERecord?id=CVE-2026-143218) | 2026-12-03 | Linux | Linux | 7.3 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143217](https://www.cve.org/CVERecord?id=CVE-2026-143217) | 2026-12-03 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143210](https://www.cve.org/CVERecord?id=CVE-2026-143210) | 2026-12-03 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143205](https://www.cve.org/CVERecord?id=CVE-2026-143205) | 2026-12-03 | Linux | Linux | 7.4 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143204](https://www.cve.org/CVERecord?id=CVE-2026-143204) | 2026-12-03 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143203](https://www.cve.org/CVERecord?id=CVE-2026-143203) | 2026-12-03 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143202](https://www.cve.org/CVERecord?id=CVE-2026-143202) | 2026-12-03 | Linux | Linux |  |  | Kyle Zeng reported that such a packet can reach XFRM input still holding the prefetched, non refcounted, socket set by early demux, which can then outlive its RCU grace period. |
| [CVE-2026-143201](https://www.cve.org/CVERecord?id=CVE-2026-143201) | 2026-12-03 | Linux | Linux | 7.4 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143173](https://www.cve.org/CVERecord?id=CVE-2026-143173) | 2026-12-03 | Linux | Linux | 7.0 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143164](https://www.cve.org/CVERecord?id=CVE-2026-143164) | 2026-12-03 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143161](https://www.cve.org/CVERecord?id=CVE-2026-143161) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143148](https://www.cve.org/CVERecord?id=CVE-2026-143148) | 2026-12-03 | Linux | Linux | 7.7 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143147](https://www.cve.org/CVERecord?id=CVE-2026-143147) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143138](https://www.cve.org/CVERecord?id=CVE-2026-143138) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-143083](https://www.cve.org/CVERecord?id=CVE-2026-143083) | 2026-12-03 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-142136](https://www.cve.org/CVERecord?id=CVE-2026-142136) | 2026-12-02 | Red Hat | Red Hat Build of Keycloak | 8.1 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-127929](https://www.cve.org/CVERecord?id=CVE-2026-127929) | 2026-12-02 | djangoproject | Django | 2.7 |  | OpenAI \| Jacob Walls \| Sarah Boyce \| Jacob Walls |
| [CVE-2026-141905](https://www.cve.org/CVERecord?id=CVE-2026-141905) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Concurrent execution using shared resource with improper synchronization in V8 (crbug 581561328; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141895](https://www.cve.org/CVERecord?id=CVE-2026-141895) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) High: Code injection in V8 (crbug 581561827; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141886](https://www.cve.org/CVERecord?id=CVE-2026-141886) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Type confusion in V8 (crbug 582801359; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141876](https://www.cve.org/CVERecord?id=CVE-2026-141876) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Type confusion in V8 (crbug 581085117; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141867](https://www.cve.org/CVERecord?id=CVE-2026-141867) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in Turbolev (crbug 587040688; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141865](https://www.cve.org/CVERecord?id=CVE-2026-141865) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Out of bounds write in V8 (crbug 582140839; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141852](https://www.cve.org/CVERecord?id=CVE-2026-141852) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Integer overflow in V8 (crbug 582863246; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141850](https://www.cve.org/CVERecord?id=CVE-2026-141850) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Use after free in V8 (crbug 590127500; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141846](https://www.cve.org/CVERecord?id=CVE-2026-141846) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Use after free in V8 (crbug 581678461; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141828](https://www.cve.org/CVERecord?id=CVE-2026-141828) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Out of bounds read in V8 (crbug 581676353; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141821](https://www.cve.org/CVERecord?id=CVE-2026-141821) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Race condition in V8 (crbug 581436208; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141812](https://www.cve.org/CVERecord?id=CVE-2026-141812) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Use after free in V8 (crbug 582143775; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141798](https://www.cve.org/CVERecord?id=CVE-2026-141798) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Buffer overflow in V8 (crbug 585624832; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141795](https://www.cve.org/CVERecord?id=CVE-2026-141795) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585624828; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141793](https://www.cve.org/CVERecord?id=CVE-2026-141793) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585624825; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141792](https://www.cve.org/CVERecord?id=CVE-2026-141792) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Out of bounds read in V8 (crbug 585624824; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141791](https://www.cve.org/CVERecord?id=CVE-2026-141791) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585624823; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141789](https://www.cve.org/CVERecord?id=CVE-2026-141789) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Out of bounds write in V8 (crbug 585624821; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141768](https://www.cve.org/CVERecord?id=CVE-2026-141768) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Use after free in V8 (crbug 581560002; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141767](https://www.cve.org/CVERecord?id=CVE-2026-141767) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Out of bounds write in V8 (crbug 581085888; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141764](https://www.cve.org/CVERecord?id=CVE-2026-141764) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) Critical: Out of bounds read in Blink (crbug 589817014; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141748](https://www.cve.org/CVERecord?id=CVE-2026-141748) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585614985; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141735](https://www.cve.org/CVERecord?id=CVE-2026-141735) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Use after free in V8 (crbug 582865524; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141732](https://www.cve.org/CVERecord?id=CVE-2026-141732) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) High: Use after free in Skia (crbug 574044271; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141730](https://www.cve.org/CVERecord?id=CVE-2026-141730) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (kylebot) Medium: Race condition in V8 (crbug 581561962; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141697](https://www.cve.org/CVERecord?id=CVE-2026-141697) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585625644; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141695](https://www.cve.org/CVERecord?id=CVE-2026-141695) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Out of bounds read in V8 (crbug 585625642; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-141693](https://www.cve.org/CVERecord?id=CVE-2026-141693) | Reserved | Google | Chrome |  |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 585625640; https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html) |
| [CVE-2026-115423](https://www.cve.org/CVERecord?id=CVE-2026-115423) | 2026-12-01 | Red Hat | Red Hat Enterprise Linux 10 | 6.5 |  | Red Hat would like to thank Dave Aitel (OpenAI) for reporting this issue. |
| [CVE-2026-139610](https://www.cve.org/CVERecord?id=CVE-2026-139610) | 2026-11-30 | Linux | Linux | 7.0 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-139100](https://www.cve.org/CVERecord?id=CVE-2026-139100) | 2026-11-30 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-139098](https://www.cve.org/CVERecord?id=CVE-2026-139098) | 2026-11-30 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-139096](https://www.cve.org/CVERecord?id=CVE-2026-139096) | 2026-11-30 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-139017](https://www.cve.org/CVERecord?id=CVE-2026-139017) | 2026-11-30 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-115422](https://www.cve.org/CVERecord?id=CVE-2026-115422) | 2026-11-30 | Red Hat | Red Hat Enterprise Linux 7 Extended Lifecycle Support | 9.8 |  | Red Hat would like to thank Dave Aitel (OpenAI) for reporting this issue. |
| [CVE-2026-100026](https://www.cve.org/CVERecord?id=CVE-2026-100026) | 2026-11-30 | Linux | Linux | 8.1 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99915](https://www.cve.org/CVERecord?id=CVE-2026-99915) | 2026-11-30 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99835](https://www.cve.org/CVERecord?id=CVE-2026-99835) | 2026-11-30 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99834](https://www.cve.org/CVERecord?id=CVE-2026-99834) | 2026-11-30 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-136703](https://www.cve.org/CVERecord?id=CVE-2026-136703) | 2026-11-25 | Red Hat | Red Hat Build of Keycloak | 4.3 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-136451](https://www.cve.org/CVERecord?id=CVE-2026-136451) | 2026-11-25 | Red Hat | Red Hat Build of Keycloak | 6.8 |  | Red Hat would like to thank Bruno Oliveira(abstractj) in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-136227](https://www.cve.org/CVERecord?id=CVE-2026-136227) | 2026-11-24 | Mozilla | Thunderbird | 4.3 |  | Jeffrey Crowell - OpenAI Codex Security |
| [CVE-2026-135609](https://www.cve.org/CVERecord?id=CVE-2026-135609) | 2026-11-24 | Mozilla | Firefox | 8.2 |  | OpenAI Security Research |
| [CVE-2026-135608](https://www.cve.org/CVERecord?id=CVE-2026-135608) | 2026-11-24 | Mozilla | Firefox | 6.5 |  | OpenAI Security Research |
| [CVE-2026-135581](https://www.cve.org/CVERecord?id=CVE-2026-135581) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | Hyeonjun Ahn, OpenAI Codex Security (kylebot) and dodoh4t |
| [CVE-2026-135551](https://www.cve.org/CVERecord?id=CVE-2026-135551) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Security Research |
| [CVE-2026-135550](https://www.cve.org/CVERecord?id=CVE-2026-135550) | 2026-11-24 | Mozilla | Firefox | 7.1 |  | OpenAI Security Research |
| [CVE-2026-135549](https://www.cve.org/CVERecord?id=CVE-2026-135549) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Security Research |
| [CVE-2026-135548](https://www.cve.org/CVERecord?id=CVE-2026-135548) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Security Research |
| [CVE-2026-135547](https://www.cve.org/CVERecord?id=CVE-2026-135547) | 2026-11-24 | Mozilla | Firefox | 9.6 |  | OpenAI Security Research |
| [CVE-2026-135546](https://www.cve.org/CVERecord?id=CVE-2026-135546) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Security Research |
| [CVE-2026-135545](https://www.cve.org/CVERecord?id=CVE-2026-135545) | 2026-11-24 | Mozilla | Firefox | 7.1 |  | OpenAI Security Research |
| [CVE-2026-135544](https://www.cve.org/CVERecord?id=CVE-2026-135544) | 2026-11-24 | Mozilla | Firefox | 7.1 |  | OpenAI Security Research |
| [CVE-2026-135543](https://www.cve.org/CVERecord?id=CVE-2026-135543) | 2026-11-24 | Mozilla | Firefox | 7.1 |  | OpenAI Security Research |
| [CVE-2026-135526](https://www.cve.org/CVERecord?id=CVE-2026-135526) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-135525](https://www.cve.org/CVERecord?id=CVE-2026-135525) | 2026-11-24 | Mozilla | Firefox | 9.6 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-135524](https://www.cve.org/CVERecord?id=CVE-2026-135524) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-135523](https://www.cve.org/CVERecord?id=CVE-2026-135523) | 2026-11-24 | Mozilla | Firefox | 7.1 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-135522](https://www.cve.org/CVERecord?id=CVE-2026-135522) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-135515](https://www.cve.org/CVERecord?id=CVE-2026-135515) | 2026-11-24 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-135261](https://www.cve.org/CVERecord?id=CVE-2026-135261) | 2026-11-23 | MISP | MISP | 6.9 |  | Francois-Xavier Stellamans from the NATO Cyber Security Centre with OpenAI Daybreak support (using GPT5.6-Cyber) \| iglocska \| Claude Opus 5.5 |
| [CVE-2026-135260](https://www.cve.org/CVERecord?id=CVE-2026-135260) | 2026-11-23 | MISP | MISP | 6.9 |  | Francois-Xavier Stellamans from the NATO Cyber Security Centre with OpenAI Daybreak support (using GPT5.6-Cyber) \| iglocska \| Claude Opus 5.5 |
| [CVE-2026-135259](https://www.cve.org/CVERecord?id=CVE-2026-135259) | 2026-11-23 | MISP | MISP | 5.3 |  | Francois-Xavier Stellamans from the NATO Cyber Security Centre with OpenAI Daybreak support (using GPT5.6-Cyber) \| iglocska \| Claude Opus 5.5 |
| [CVE-2026-135258](https://www.cve.org/CVERecord?id=CVE-2026-135258) | 2026-11-23 | MISP | MISP | 7.1 |  | Francois-Xavier Stellamans from the NATO Cyber Security Centre with OpenAI Daybreak support (using GPT5.6-Cyber) \| iglocska \| Claude Opus 5.5 |
| [CVE-2026-133226](https://www.cve.org/CVERecord?id=CVE-2026-133226) | 2026-11-20 | Red Hat | Red Hat Build of Keycloak | 4.3 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-133225](https://www.cve.org/CVERecord?id=CVE-2026-133225) | 2026-11-20 | Red Hat | Red Hat Build of Keycloak | 5.4 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-133224](https://www.cve.org/CVERecord?id=CVE-2026-133224) | 2026-11-20 | Red Hat | Red Hat Build of Keycloak | 5.4 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-99804](https://www.cve.org/CVERecord?id=CVE-2026-99804) | 2026-11-20 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99798](https://www.cve.org/CVERecord?id=CVE-2026-99798) | 2026-11-20 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99762](https://www.cve.org/CVERecord?id=CVE-2026-99762) | 2026-11-20 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99709](https://www.cve.org/CVERecord?id=CVE-2026-99709) | 2026-11-20 | Linux | Linux |  |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99707](https://www.cve.org/CVERecord?id=CVE-2026-99707) | 2026-11-20 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99706](https://www.cve.org/CVERecord?id=CVE-2026-99706) | 2026-11-20 | Linux | Linux |  |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99688](https://www.cve.org/CVERecord?id=CVE-2026-99688) | 2026-11-20 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99603](https://www.cve.org/CVERecord?id=CVE-2026-99603) | 2026-11-20 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99583](https://www.cve.org/CVERecord?id=CVE-2026-99583) | 2026-11-20 | Linux | Linux | 7.8 |  | Bug found and triaged by OpenAI Security Research and validated by Trail of Bits. |
| [CVE-2026-99580](https://www.cve.org/CVERecord?id=CVE-2026-99580) | 2026-11-20 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> \| Tested-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-133430](https://www.cve.org/CVERecord?id=CVE-2026-133430) | 2026-11-19 | Red Hat | Red Hat Build of Keycloak | 5.4 |  | Red Hat would like to thank Bruno Oliveira - abstractj (in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-99463](https://www.cve.org/CVERecord?id=CVE-2026-99463) | 2026-11-19 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99460](https://www.cve.org/CVERecord?id=CVE-2026-99460) | 2026-11-19 | Linux | Linux | 8.1 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99457](https://www.cve.org/CVERecord?id=CVE-2026-99457) | 2026-11-19 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-132144](https://www.cve.org/CVERecord?id=CVE-2026-132144) | 2026-11-18 | misp | misp | 8.3 |  | Francois-Xavier Stellamans from the NATO Cyber Security Centre with OpenAI Daybreak support (using GPT5.6-Cyber) \| iglocska \| Claude Opus 5.5 |
| [CVE-2026-116306](https://www.cve.org/CVERecord?id=CVE-2026-116306) | 2026-11-12 | n/a | PostgreSQL | 8.8 |  | The PostgreSQL project thanks OpenAI Codex Security, Bronson Yen, and Mehmet D. INCE for reporting this problem. |
| [CVE-2026-6460](https://www.cve.org/CVERecord?id=CVE-2026-6460) | 2026-11-12 | n/a | PostgreSQL | 8.8 |  | The PostgreSQL project thanks Andrew Gierth, Alexander Lakhin, Francesco Verardi, Hcamael, Tomer Fichman, OpenAI Security Research Team, Mehmet Ince @mdisec, Bryan Green, Sumedh Pathak, Nicholas Carlini, Sergey Shinderuk, Yuxiao Guo, Nikhil Sontakke, Stephan Lipp, and Daniel Bakker for reporting this problem. |
| [CVE-2026-126916](https://www.cve.org/CVERecord?id=CVE-2026-126916) | 2026-11-11 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Integer overflow in V8 (crbug 574025697; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop_01744469280.html) |
| [CVE-2026-126888](https://www.cve.org/CVERecord?id=CVE-2026-126888) | 2026-11-11 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Buffer overflow in Turbolev (crbug 577461556; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop_01744469280.html) |
| [CVE-2026-126874](https://www.cve.org/CVERecord?id=CVE-2026-126874) | 2026-11-11 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Type confusion in V8 (crbug 576439987; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop_01744469280.html) |
| [CVE-2026-123829](https://www.cve.org/CVERecord?id=CVE-2026-123829) | 2026-11-11 | nodejs | node | 2.5 |  | Trail of Bits (OpenAI) \| RafaelGSS \| UlisesGascon \| aduh95 |
| [CVE-2026-0331](https://www.cve.org/CVERecord?id=CVE-2026-0331) | 2026-11-11 | Palo Alto Networks | Cloud NGFW | 6.6 |  | OpenAI \| Rotem Bar (internal reporter) |
| [CVE-2026-0329](https://www.cve.org/CVERecord?id=CVE-2026-0329) | 2026-11-11 | Palo Alto Networks | Cloud NGFW | 4.6 |  | OpenAI \| Rotem Bar (internal reporter) \| Ben Nott (internal reporter) |
| [CVE-2026-0328](https://www.cve.org/CVERecord?id=CVE-2026-0328) | 2026-11-11 | Palo Alto Networks | Cloud NGFW | 2.7 |  | OpenAI \| Rotem Bar (internal reporter) |
| [CVE-2026-0327](https://www.cve.org/CVERecord?id=CVE-2026-0327) | 2026-11-11 | Palo Alto Networks | Cloud NGFW | 2.3 |  | OpenAI |
| [CVE-2026-0326](https://www.cve.org/CVERecord?id=CVE-2026-0326) | 2026-11-11 | Palo Alto Networks | Cloud NGFW | 1.7 |  | OpenAI \| Rotem Bar (internal reporter) \| Ben Nott (internal reporter) |
| [CVE-2026-124904](https://www.cve.org/CVERecord?id=CVE-2026-124904) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124899](https://www.cve.org/CVERecord?id=CVE-2026-124899) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124898](https://www.cve.org/CVERecord?id=CVE-2026-124898) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124897](https://www.cve.org/CVERecord?id=CVE-2026-124897) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124896](https://www.cve.org/CVERecord?id=CVE-2026-124896) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124895](https://www.cve.org/CVERecord?id=CVE-2026-124895) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124894](https://www.cve.org/CVERecord?id=CVE-2026-124894) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124893](https://www.cve.org/CVERecord?id=CVE-2026-124893) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124892](https://www.cve.org/CVERecord?id=CVE-2026-124892) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124891](https://www.cve.org/CVERecord?id=CVE-2026-124891) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124890](https://www.cve.org/CVERecord?id=CVE-2026-124890) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124889](https://www.cve.org/CVERecord?id=CVE-2026-124889) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124888](https://www.cve.org/CVERecord?id=CVE-2026-124888) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124887](https://www.cve.org/CVERecord?id=CVE-2026-124887) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124886](https://www.cve.org/CVERecord?id=CVE-2026-124886) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124885](https://www.cve.org/CVERecord?id=CVE-2026-124885) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124884](https://www.cve.org/CVERecord?id=CVE-2026-124884) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124883](https://www.cve.org/CVERecord?id=CVE-2026-124883) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124882](https://www.cve.org/CVERecord?id=CVE-2026-124882) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124881](https://www.cve.org/CVERecord?id=CVE-2026-124881) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124880](https://www.cve.org/CVERecord?id=CVE-2026-124880) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124879](https://www.cve.org/CVERecord?id=CVE-2026-124879) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124878](https://www.cve.org/CVERecord?id=CVE-2026-124878) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124877](https://www.cve.org/CVERecord?id=CVE-2026-124877) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124872](https://www.cve.org/CVERecord?id=CVE-2026-124872) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-124858](https://www.cve.org/CVERecord?id=CVE-2026-124858) | 2026-11-10 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-115791](https://www.cve.org/CVERecord?id=CVE-2026-115791) | 2026-11-10 | Python Software Foundation | CPython | 5.3 |  | Jelle Zijlstra (https://github.com/jelle-openai) \| Victor Stinner (https://github.com/vstinner) \| Ethan Furman (https://github.com/ethanfurman) \| Kirill Podoprigora (https://github.com/Eclips4) \| Seth Larson (https://github.com/sethmlarson) |
| [CVE-2026-96447](https://www.cve.org/CVERecord?id=CVE-2026-96447) | 2026-11-06 | Red Hat | Red Hat Build of Keycloak | 4.2 |  | Red Hat would like to thank Bruno Oliveira of IBM in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-96453](https://www.cve.org/CVERecord?id=CVE-2026-96453) | 2026-11-05 | Red Hat | Red Hat AMQ Broker 7 | 8.0 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-121166](https://www.cve.org/CVERecord?id=CVE-2026-121166) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in PDFium (crbug 566111382; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121127](https://www.cve.org/CVERecord?id=CVE-2026-121127) | 2026-11-03 | Google | Chrome | 8.8 |  | kylebot High: Use after free in WebAudio (crbug 573836121; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121092](https://www.cve.org/CVERecord?id=CVE-2026-121092) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) Low: Uncontrolled recursion in SVG (crbug 565674533; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121082](https://www.cve.org/CVERecord?id=CVE-2026-121082) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 567222737; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121068](https://www.cve.org/CVERecord?id=CVE-2026-121068) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 577327383; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121057](https://www.cve.org/CVERecord?id=CVE-2026-121057) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Type confusion in V8 (crbug 574038247; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121048](https://www.cve.org/CVERecord?id=CVE-2026-121048) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) Medium: Race condition in V8 (crbug 567169222; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-121047](https://www.cve.org/CVERecord?id=CVE-2026-121047) | 2026-11-03 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Buffer overflow in Media (crbug 566251701; https://chromereleases.googleblog.com/2026/11/stable-channel-update-for-desktop.html) |
| [CVE-2026-99236](https://www.cve.org/CVERecord?id=CVE-2026-99236) | 2026-11-02 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99223](https://www.cve.org/CVERecord?id=CVE-2026-99223) | 2026-11-02 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-112375](https://www.cve.org/CVERecord?id=CVE-2026-112375) | 2026-10-28 | Apache Software Foundation | Apache Kafka | 6.5 |  | Arthur Chan <arthur.chan@adalogics.com>, Ada Logics and Anthropic Research \| OpenAI Codex Security - Amy Burnett and Khai Tran \| Mickael Maison <mickael.maison@gmail.com> \| Manikumar Reddy <manikumar.reddy@gmail.com> \| Chia-Ping Tsai <chia7712@gmail.com> |
| [CVE-2026-99211](https://www.cve.org/CVERecord?id=CVE-2026-99211) | 2026-10-28 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99203](https://www.cve.org/CVERecord?id=CVE-2026-99203) | 2026-10-28 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99201](https://www.cve.org/CVERecord?id=CVE-2026-99201) | 2026-10-28 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-99175](https://www.cve.org/CVERecord?id=CVE-2026-99175) | 2026-10-28 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-118350](https://www.cve.org/CVERecord?id=CVE-2026-118350) | 2026-10-27 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in Turbolev (crbug 567129324; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_0562499947.html) |
| [CVE-2026-118345](https://www.cve.org/CVERecord?id=CVE-2026-118345) | 2026-10-27 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Buffer overflow in PDFium (crbug 574061024; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_0562499947.html) |
| [CVE-2026-118334](https://www.cve.org/CVERecord?id=CVE-2026-118334) | 2026-10-27 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Use after free in ImageCapture (crbug 574027204; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_0562499947.html) |
| [CVE-2026-118313](https://www.cve.org/CVERecord?id=CVE-2026-118313) | 2026-10-27 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) High: Out of bounds write in Video (crbug 574032795; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_0562499947.html) |
| [CVE-2026-118017](https://www.cve.org/CVERecord?id=CVE-2026-118017) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118016](https://www.cve.org/CVERecord?id=CVE-2026-118016) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118015](https://www.cve.org/CVERecord?id=CVE-2026-118015) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118014](https://www.cve.org/CVERecord?id=CVE-2026-118014) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118013](https://www.cve.org/CVERecord?id=CVE-2026-118013) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118012](https://www.cve.org/CVERecord?id=CVE-2026-118012) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118011](https://www.cve.org/CVERecord?id=CVE-2026-118011) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-118008](https://www.cve.org/CVERecord?id=CVE-2026-118008) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-117954](https://www.cve.org/CVERecord?id=CVE-2026-117954) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117953](https://www.cve.org/CVERecord?id=CVE-2026-117953) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117952](https://www.cve.org/CVERecord?id=CVE-2026-117952) | 2026-10-27 | Mozilla | Firefox | 8.1 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117951](https://www.cve.org/CVERecord?id=CVE-2026-117951) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117950](https://www.cve.org/CVERecord?id=CVE-2026-117950) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117949](https://www.cve.org/CVERecord?id=CVE-2026-117949) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117948](https://www.cve.org/CVERecord?id=CVE-2026-117948) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117947](https://www.cve.org/CVERecord?id=CVE-2026-117947) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117946](https://www.cve.org/CVERecord?id=CVE-2026-117946) | 2026-10-27 | Mozilla | Firefox | 9.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117945](https://www.cve.org/CVERecord?id=CVE-2026-117945) | 2026-10-27 | Mozilla | Firefox | 9.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117944](https://www.cve.org/CVERecord?id=CVE-2026-117944) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117943](https://www.cve.org/CVERecord?id=CVE-2026-117943) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117942](https://www.cve.org/CVERecord?id=CVE-2026-117942) | 2026-10-27 | Mozilla | Firefox | 7.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117941](https://www.cve.org/CVERecord?id=CVE-2026-117941) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117940](https://www.cve.org/CVERecord?id=CVE-2026-117940) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117939](https://www.cve.org/CVERecord?id=CVE-2026-117939) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117938](https://www.cve.org/CVERecord?id=CVE-2026-117938) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117937](https://www.cve.org/CVERecord?id=CVE-2026-117937) | 2026-10-27 | Mozilla | Firefox | 7.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117936](https://www.cve.org/CVERecord?id=CVE-2026-117936) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117935](https://www.cve.org/CVERecord?id=CVE-2026-117935) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117934](https://www.cve.org/CVERecord?id=CVE-2026-117934) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117933](https://www.cve.org/CVERecord?id=CVE-2026-117933) | 2026-10-27 | Mozilla | Firefox | 5.4 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117932](https://www.cve.org/CVERecord?id=CVE-2026-117932) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117931](https://www.cve.org/CVERecord?id=CVE-2026-117931) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117930](https://www.cve.org/CVERecord?id=CVE-2026-117930) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117922](https://www.cve.org/CVERecord?id=CVE-2026-117922) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117921](https://www.cve.org/CVERecord?id=CVE-2026-117921) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | OpenAI Codex Security (kylebot) |
| [CVE-2026-117883](https://www.cve.org/CVERecord?id=CVE-2026-117883) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-117882](https://www.cve.org/CVERecord?id=CVE-2026-117882) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | Amy Burnett of OpenAI |
| [CVE-2026-117881](https://www.cve.org/CVERecord?id=CVE-2026-117881) | 2026-10-27 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-117879](https://www.cve.org/CVERecord?id=CVE-2026-117879) | 2026-10-27 | Mozilla | Firefox | 7.3 |  | Amy Burnett of OpenAI |
| [CVE-2026-117878](https://www.cve.org/CVERecord?id=CVE-2026-117878) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | Amy Burnett of OpenAI |
| [CVE-2026-117876](https://www.cve.org/CVERecord?id=CVE-2026-117876) | 2026-10-27 | Mozilla | Firefox | 6.3 |  | Amy Burnett of OpenAI |
| [CVE-2026-113903](https://www.cve.org/CVERecord?id=CVE-2026-113903) | 2026-10-26 | Apple | Safari | 6.5 |  | Eddy Tsalolikhin, OpenAI Codex Security - Amy Burnett, Lily Cohl (@GenericCoding) Credit from Apple security notes (https://support.apple.com/en-us/149230) |
| [CVE-2026-112698](https://www.cve.org/CVERecord?id=CVE-2026-112698) | 2026-10-26 | Apple | iOS and iPadOS | 5.5 |  | Billy Jheng Bing Jhong and Pan Zhenpeng (@Peterpan0927) of STAR Labs SG Pte. Ltd., OpenAI Credit from Apple security notes (https://support.apple.com/en-us/149230) |
| [CVE-2026-112697](https://www.cve.org/CVERecord?id=CVE-2026-112697) | 2026-10-26 | Apple | Safari | 8.8 |  | OpenAI Codex Security - Amy Burnett, 은태 장 Credit from Apple security notes (https://support.apple.com/en-us/149230) |
| [CVE-2026-112659](https://www.cve.org/CVERecord?id=CVE-2026-112659) | 2026-10-26 | Apple | Safari | 8.8 |  | OpenAI Codex Security - Amy Burnett, Chris Rohlf with Anthropic Research Credit from Apple security notes (https://support.apple.com/en-us/149230) |
| [CVE-2026-112637](https://www.cve.org/CVERecord?id=CVE-2026-112637) | 2026-10-26 | Apple | Safari | 8.8 |  | OpenAI Codex Security - Amy Burnett, Chris Rohlf with Anthropic Research, 은태 장 Credit from Apple security notes (https://support.apple.com/en-us/149230) |
| [CVE-2026-111497](https://www.cve.org/CVERecord?id=CVE-2026-111497) | 2026-10-22 | Google | Brotli | 9.2 | ✅ | OpenAI Codex Security - Khai Tran and Sylvie Mayer |
| [CVE-2026-109619](https://www.cve.org/CVERecord?id=CVE-2026-109619) | 2026-10-21 | PHP Group | PHP | 9.2 | ✅ | Wiz \| Ryan at Calif.io \| OpenAI \| Arnaud Le Blanc \| Ilija Tovilo \| Jakub Zelenka \| Nora Dossche |
| [CVE-2026-109618](https://www.cve.org/CVERecord?id=CVE-2026-109618) | 2026-10-21 | PHP Group | PHP | 9.2 | ✅ | Ryan at Calif.io \| Wiz \| OpenAI \| Arnaud Le Blanc \| Ilija Tovilo \| Jakub Zelenka \| Nora Dossche |
| [CVE-2026-94300](https://www.cve.org/CVERecord?id=CVE-2026-94300) | 2026-10-21 | ISC | BIND 9 | 8.1 |  | While this flaw was discovered in internal testing, ISC would like to thank Dave Aitel from OpenAI who independently discovered and responsibly reported the issue to ISC. |
| [CVE-2026-113338](https://www.cve.org/CVERecord?id=CVE-2026-113338) | 2026-10-20 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Use after free in Turbolev (crbug 567175125; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_02018666648.html) |
| [CVE-2026-113303](https://www.cve.org/CVERecord?id=CVE-2026-113303) | 2026-10-20 | Google | Chrome | 8.8 |  | OpenAI Codex Security (kylebot) Critical: Use after free in WebRTC (crbug 574041825; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_02018666648.html) |
| [CVE-2026-113044](https://www.cve.org/CVERecord?id=CVE-2026-113044) | 2026-10-20 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 559266116; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_02018666648.html) |
| [CVE-2026-113030](https://www.cve.org/CVERecord?id=CVE-2026-113030) | 2026-10-20 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) Medium: Use of uninitialized variable in V8 (crbug 561660149; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_02018666648.html) |
| [CVE-2026-86962](https://www.cve.org/CVERecord?id=CVE-2026-86962) | 2026-10-20 | Apple | iOS and iPadOS | 5.5 |  | OpenAI, Hüseyin Kabasakal @HuseyinK01 Credit from Apple security notes (https://support.apple.com/en-us/149034) |
| [CVE-2026-98742](https://www.cve.org/CVERecord?id=CVE-2026-98742) | 2026-10-18 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-107350](https://www.cve.org/CVERecord?id=CVE-2026-107350) | 2026-10-14 | n/a | PgBouncer | 8.8 |  | Thanks to Dave Aitel (@daveaitel-openai, OpenAI) for finding and reporting this issue. |
| [CVE-2026-109733](https://www.cve.org/CVERecord?id=CVE-2026-109733) | 2026-10-13 | Mozilla | Firefox | 8.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-109731](https://www.cve.org/CVERecord?id=CVE-2026-109731) | 2026-10-13 | Mozilla | Firefox | 5.4 |  | Amy Burnett of OpenAI |
| [CVE-2026-109728](https://www.cve.org/CVERecord?id=CVE-2026-109728) | 2026-10-13 | Mozilla | Firefox | 5.4 |  | Amy Burnett of OpenAI |
| [CVE-2026-109723](https://www.cve.org/CVERecord?id=CVE-2026-109723) | 2026-10-13 | Mozilla | Firefox | 5.4 |  | Amy Burnett of OpenAI |
| [CVE-2026-109722](https://www.cve.org/CVERecord?id=CVE-2026-109722) | 2026-10-13 | Mozilla | Firefox | 8.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-109721](https://www.cve.org/CVERecord?id=CVE-2026-109721) | 2026-10-13 | Mozilla | Firefox | 5.4 |  | Amy Burnett of OpenAI |
| [CVE-2026-109720](https://www.cve.org/CVERecord?id=CVE-2026-109720) | 2026-10-13 | Mozilla | Firefox | 7.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-109716](https://www.cve.org/CVERecord?id=CVE-2026-109716) | 2026-10-13 | Mozilla | Firefox | 8.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-109715](https://www.cve.org/CVERecord?id=CVE-2026-109715) | 2026-10-13 | Mozilla | Firefox | 8.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-95702](https://www.cve.org/CVERecord?id=CVE-2026-95702) | 2026-10-09 | Google | gVisor | 8.5 |  | Mikhail Sosonkin from OpenAI |
| [CVE-2026-107121](https://www.cve.org/CVERecord?id=CVE-2026-107121) | 2026-10-07 | Red Hat | Red Hat Build of Keycloak | 6.5 |  | Red Hat would like to thank Paul Bottinelli of Trail of Bits in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-106257](https://www.cve.org/CVERecord?id=CVE-2026-106257) | 2026-10-06 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Use after free in HTML (crbug 565674529; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_086471744.html) |
| [CVE-2026-106240](https://www.cve.org/CVERecord?id=CVE-2026-106240) | 2026-10-06 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 567177599; https://chromereleases.googleblog.com/2026/10/stable-channel-update-for-desktop_086471744.html) |
| [CVE-2026-98370](https://www.cve.org/CVERecord?id=CVE-2026-98370) | 2026-10-06 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-77185](https://www.cve.org/CVERecord?id=CVE-2026-77185) | 2026-09-30 | Apache Software Foundation | Apache MINA SSHD | 9.1 |  | Chris Jarret-Davies, OpenAI Security Research Team |
| [CVE-2026-102328](https://www.cve.org/CVERecord?id=CVE-2026-102328) | 2026-09-29 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 560536732; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_01807488085.html) |
| [CVE-2026-102326](https://www.cve.org/CVERecord?id=CVE-2026-102326) | 2026-09-29 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 560233248; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_01807488085.html) |
| [CVE-2026-102323](https://www.cve.org/CVERecord?id=CVE-2026-102323) | 2026-09-29 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 559266114; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_01807488085.html) |
| [CVE-2026-100793](https://www.cve.org/CVERecord?id=CVE-2026-100793) | 2026-09-29 | Mozilla | Thunderbird | 6.5 |  | Amy Burnett of OpenAI |
| [CVE-2026-100792](https://www.cve.org/CVERecord?id=CVE-2026-100792) | 2026-09-29 | Mozilla | Thunderbird | 7.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-98078](https://www.cve.org/CVERecord?id=CVE-2026-98078) | 2026-09-25 | Linux | Linux | 4.4 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-97596](https://www.cve.org/CVERecord?id=CVE-2026-97596) | 2026-09-25 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-97177](https://www.cve.org/CVERecord?id=CVE-2026-97177) | 2026-09-24 | Red Hat | Red Hat Build of Keycloak | 6.6 |  | Red Hat would like to thank Paul Bottinelli of Trail of Bits in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-96445](https://www.cve.org/CVERecord?id=CVE-2026-96445) | 2026-09-23 | Red Hat | Red Hat Build of Keycloak | 6.8 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-95306](https://www.cve.org/CVERecord?id=CVE-2026-95306) | 2026-09-22 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Type confusion in V8 (crbug 560536735; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0856730748.html) |
| [CVE-2026-95304](https://www.cve.org/CVERecord?id=CVE-2026-95304) | 2026-09-22 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Out of bounds write in V8 (crbug 560536731; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0856730748.html) |
| [CVE-2026-94001](https://www.cve.org/CVERecord?id=CVE-2026-94001) | 2026-09-19 | Red Hat | Red Hat Build of Keycloak | 6.5 |  | Red Hat would like to thank Paul Bottinelli of Trail of Bits in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-93095](https://www.cve.org/CVERecord?id=CVE-2026-93095) | 2026-09-17 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-90997](https://www.cve.org/CVERecord?id=CVE-2026-90997) | 2026-09-17 | Keycloak | Keycloak | 7.4 |  | Red Hat would like to thank Bruno Oliveira of IBM in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-18212](https://www.cve.org/CVERecord?id=CVE-2026-18212) | 2026-09-16 | Red Hat | Red Hat build of Keycloak 26.4 | 7.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-92054](https://www.cve.org/CVERecord?id=CVE-2026-92054) | 2026-09-15 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-87639](https://www.cve.org/CVERecord?id=CVE-2026-87639) | 2026-09-08 | Google | Chrome | 8.3 |  | OpenAI Codex Security (amyb) High: Use after free in WebPackaging (crbug 544415098; https://chromereleases.googleblog.com/2026/09/stable-channel-update-for-desktop_0808145027.html) |
| [CVE-2026-81376](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-81376) | 2026-09-08 | Microsoft | Visual Studio Code | 9.6 |  | 陳宥升 (CheN..) \| Jebeen Lee \| Thomas Neil James Shadwell (zemnmez) with OpenAI \| Oran with Palo Alto Networks \| Tarek Nakkouch \| ko41a Credit from MSRC Security Update Guide acknowledgments |
| [CVE-2026-70334](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-70334) | 2026-09-08 | Microsoft | Visual Studio Code | 7.8 |  | Khai Tran with OpenAI \| Rubin Ownz \| Luat Nguyen with CyberJutsu Academy Credit from MSRC Security Update Guide acknowledgments |
| [CVE-2026-69325](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69325) | 2026-09-08 | Microsoft | Microsoft JScript | 8.1 |  | Hung Nguyen (mov) of Calif.io in collaboration with OpenAI Codex Security Credit from MSRC Security Update Guide acknowledgments |
| [CVE-2026-18922](https://www.cve.org/CVERecord?id=CVE-2026-18922) | 2026-09-07 | Red Hat | Red Hat Directory Server 11.7 E4S for RHEL 8 | 9.8 |  | Red Hat would like to thank Chris Jarrett-Davies (OpenAI Security Research) for reporting this issue. |
| [CVE-2026-80841](https://www.cve.org/CVERecord?id=CVE-2026-80841) | 2026-09-04 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-80840](https://www.cve.org/CVERecord?id=CVE-2026-80840) | 2026-09-04 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-80839](https://www.cve.org/CVERecord?id=CVE-2026-80839) | 2026-09-04 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-80838](https://www.cve.org/CVERecord?id=CVE-2026-80838) | 2026-09-04 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-80778](https://www.cve.org/CVERecord?id=CVE-2026-80778) | 2026-09-04 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-80521](https://www.cve.org/CVERecord?id=CVE-2026-80521) | 2026-08-26 | Linux | Linux | 7.8 |  | Kyle Zeng reported that GC could free a dead SCC partially. \| Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-74753](https://www.cve.org/CVERecord?id=CVE-2026-74753) | 2026-08-26 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-70551](https://www.cve.org/CVERecord?id=CVE-2026-70551) | 2026-08-25 | jfrog | artifactory | 8.5 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-70550](https://www.cve.org/CVERecord?id=CVE-2026-70550) | 2026-08-25 | jfrog | artifactory | 6.5 |  | Khai Tran \| OpenAI |
| [CVE-2026-70548](https://www.cve.org/CVERecord?id=CVE-2026-70548) | 2026-08-25 | jfrog | artifactory | 3.5 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-69104](https://www.cve.org/CVERecord?id=CVE-2026-69104) | 2026-08-25 | jfrog | artifactory | 7.6 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-74669](https://www.cve.org/CVERecord?id=CVE-2026-74669) | 2026-08-22 | Linux | Linux | 9.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-74630](https://www.cve.org/CVERecord?id=CVE-2026-74630) | 2026-08-22 | Linux | Linux | 7.8 |  | Bug found and triaged by OpenAI Security Research and validated by Trail of Bits |
| [CVE-2026-49428](https://www.cve.org/CVERecord?id=CVE-2026-49428) | 2026-08-19 | FreeBSD | FreeBSD | 8.4 |  | Chris Jarrett-Davies of the OpenAI Codex Security Team |
| [CVE-2026-49427](https://www.cve.org/CVERecord?id=CVE-2026-49427) | 2026-08-19 | FreeBSD | FreeBSD | 8.8 |  | Chris Jarrett-Davies of the OpenAI Codex Security Team |
| [CVE-2026-76045](https://www.cve.org/CVERecord?id=CVE-2026-76045) | 2026-08-18 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Use after free in WebGL (crbug 543082390; https://chromereleases.googleblog.com/2026/08/stable-channel-update-for-desktop_0826575033.html) |
| [CVE-2026-74984](https://www.cve.org/CVERecord?id=CVE-2026-74984) | 2026-08-18 | Mozilla | Firefox | 6.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-74944](https://www.cve.org/CVERecord?id=CVE-2026-74944) | 2026-08-18 | Mozilla | Firefox | 9.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-74938](https://www.cve.org/CVERecord?id=CVE-2026-74938) | 2026-08-18 | Mozilla | Firefox | 9.1 |  | Amy Burnett of OpenAI |
| [CVE-2026-74937](https://www.cve.org/CVERecord?id=CVE-2026-74937) | 2026-08-18 | Mozilla | Firefox | 8.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-74936](https://www.cve.org/CVERecord?id=CVE-2026-74936) | 2026-08-18 | Mozilla | Firefox | 9.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-19608](https://www.cve.org/CVERecord?id=CVE-2026-19608) | 2026-08-18 | Red Hat | Red Hat Build of Keycloak | 5.3 |  | Red Hat would like to thank Paul Bottinelli of Trail of Bits in collaboration with OpenAI for reporting this issue. |
| [CVE-2026-74339](https://www.cve.org/CVERecord?id=CVE-2026-74339) | 2026-08-15 | Linux | Linux |  |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-74290](https://www.cve.org/CVERecord?id=CVE-2026-74290) | 2026-08-15 | Linux | Linux |  |  | Reported-by: Kyle Zeng <kylebot@openai.com> \| Tested-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-72408](https://www.cve.org/CVERecord?id=CVE-2026-72408) | 2026-08-15 | Linux | Linux | 10.0 |  | Reported-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-72164](https://www.cve.org/CVERecord?id=CVE-2026-72164) | 2026-08-15 | Linux | Linux | 7.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-16238](https://www.cve.org/CVERecord?id=CVE-2026-16238) | 2026-08-13 | n/a | PostgreSQL | 8.8 |  | The PostgreSQL project thanks Amy Burnett (OpenAI Codex Security) for reporting this problem. |
| [CVE-2026-14680](https://www.cve.org/CVERecord?id=CVE-2026-14680) | 2026-08-13 | n/a | PostgreSQL | 8.8 |  | The PostgreSQL project thanks Amy Burnett (OpenAI Codex Security) for reporting this problem. |
| [CVE-2026-14669](https://www.cve.org/CVERecord?id=CVE-2026-14669) | 2026-08-13 | n/a | PostgreSQL | 8.8 |  | The PostgreSQL project thanks Hcamael, Amjad Shahzad, Tomer Fichman, Zheng Yu, Amy Burnett (OpenAI Codex Security), Rick de Jager, Heewon Song, Sylvie Mayer, Aleksander Alekseev, and Hillai Ben Sasson for reporting this problem. |
| [CVE-2026-73432](https://www.cve.org/CVERecord?id=CVE-2026-73432) | 2026-08-12 | vulnerability-lookup | vulnerability-lookup | 5.1 |  | openai/gpt-5.5-cyber-preview (reasoning level: high) \| EUVD @ ENISA Team \| Cedric Bonhomme \| Alexandre Dulaunoy |
| [CVE-2026-73431](https://www.cve.org/CVERecord?id=CVE-2026-73431) | 2026-08-12 | vulnerability-lookup | vulnerability-lookup | 8.8 |  | openai/gpt-5.5-cyber-preview (reasoning level: high) \| EUVD @ ENISA Team \| Cedric Bonhomme \| Alexandre Dulaunoy |
| [CVE-2026-73405](https://www.cve.org/CVERecord?id=CVE-2026-73405) | 2026-08-12 | vulnerability-lookup | vulnerability-lookup | 5.3 |  | openai/gpt-5.5-cyber-preview (reasoning level: high) \| EUVD @ ENISA Team \| Cedric Bonhomme \| Alexandre Dulaunoy |
| [CVE-2026-73374](https://www.cve.org/CVERecord?id=CVE-2026-73374) | 2026-08-12 | vulnerability-lookup | vulnerability-lookup | 6.1 |  | openai/gpt-5.5-cyber-preview (reasoning level: high) \| EUVD @ ENISA Team \| Cedric Bonhomme \| Alexandre Dulaunoy |
| [CVE-2026-70547](https://www.cve.org/CVERecord?id=CVE-2026-70547) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-69105](https://www.cve.org/CVERecord?id=CVE-2026-69105) | 2026-08-12 | jfrog | artifactory | 8.1 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-68759](https://www.cve.org/CVERecord?id=CVE-2026-68759) | 2026-08-12 | jfrog | artifactory | 7.2 |  | OpenAI |
| [CVE-2026-68758](https://www.cve.org/CVERecord?id=CVE-2026-68758) | 2026-08-12 | jfrog | artifactory | 6.5 |  | Khai Tran \| OpenAI |
| [CVE-2026-68755](https://www.cve.org/CVERecord?id=CVE-2026-68755) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-68754](https://www.cve.org/CVERecord?id=CVE-2026-68754) | 2026-08-12 | jfrog | artifactory | 6.5 |  | Khai Tran \| OpenAI |
| [CVE-2026-68753](https://www.cve.org/CVERecord?id=CVE-2026-68753) | 2026-08-12 | jfrog | artifactory | 5.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-68752](https://www.cve.org/CVERecord?id=CVE-2026-68752) | 2026-08-12 | jfrog | artifactory | 7.2 |  | OpenAI |
| [CVE-2026-66384](https://www.cve.org/CVERecord?id=CVE-2026-66384) | 2026-08-12 | jfrog | artifactory | 5.3 | ✅ | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-66382](https://www.cve.org/CVERecord?id=CVE-2026-66382) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66381](https://www.cve.org/CVERecord?id=CVE-2026-66381) | 2026-08-12 | jfrog | artifactory | 5.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66380](https://www.cve.org/CVERecord?id=CVE-2026-66380) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66379](https://www.cve.org/CVERecord?id=CVE-2026-66379) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66378](https://www.cve.org/CVERecord?id=CVE-2026-66378) | 2026-08-12 | jfrog | artifactory | 4.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66377](https://www.cve.org/CVERecord?id=CVE-2026-66377) | 2026-08-12 | jfrog | artifactory | 5.3 |  | Khai Tran \| OpenAI |
| [CVE-2026-66375](https://www.cve.org/CVERecord?id=CVE-2026-66375) | 2026-08-12 | jfrog | artifactory | 8.1 |  | Khai Tran \| OpenAI |
| [CVE-2026-66016](https://www.cve.org/CVERecord?id=CVE-2026-66016) | 2026-08-12 | jfrog | artifactory | 6.7 |  | Matthew Bryant \| OpenAI |
| [CVE-2026-65926](https://www.cve.org/CVERecord?id=CVE-2026-65926) | 2026-08-12 | jfrog | artifactory | 3.1 |  | Khai Tran \| OpenAI |
| [CVE-2026-69320](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-69320) | 2026-08-11 | Microsoft | Visual Studio Code | 8.8 |  | Thomas Neil James Shadwell (zemnmez) with OpenAI Credit from MSRC Security Update Guide acknowledgments |
| [CVE-2026-54981](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-54981) | 2026-08-11 | Microsoft | Visual Studio Code Python Extension | 7.8 |  | Thomas Neil James Shadwell (zemnmez) with OpenAI Credit from MSRC Security Update Guide acknowledgments |
| [CVE-2026-68123](https://www.cve.org/CVERecord?id=CVE-2026-68123) | 2026-08-10 | Linux | Linux | 9.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-19162](https://www.cve.org/CVERecord?id=CVE-2026-19162) | 2026-08-06 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) High: Out of bounds write in V8 (crbug 536271629; https://chromereleases.googleblog.com/2026/08/stable-channel-update-for-desktop_01193673229.html) |
| [CVE-2026-16443](https://www.cve.org/CVERecord?id=CVE-2026-16443) | 2026-08-05 | Red Hat | Red Hat build of Keycloak 26.4 | 7.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16442](https://www.cve.org/CVERecord?id=CVE-2026-16442) | 2026-08-05 | Red Hat | Red Hat build of Keycloak 26.4 | 7.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16100](https://www.cve.org/CVERecord?id=CVE-2026-16100) | 2026-08-05 | Red Hat | Red Hat build of Keycloak 26.6 | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16071](https://www.cve.org/CVERecord?id=CVE-2026-16071) | 2026-08-05 | Red Hat | Red Hat build of Keycloak 26.4 | 5.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18569](https://www.cve.org/CVERecord?id=CVE-2026-18569) | 2026-08-04 | Red Hat | Red Hat Build of Keycloak | 3.7 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18651](https://www.cve.org/CVERecord?id=CVE-2026-18651) | 2026-08-03 | Red Hat | Red Hat Directory Server 11 | 5.4 |  | Red Hat would like to thank Andrew Rukin (Arenadata) and Chris Jarrett-Davies (OpenAI Security Research) for reporting this issue. |
| [CVE-2026-18573](https://www.cve.org/CVERecord?id=CVE-2026-18573) | 2026-08-02 | Red Hat | Red Hat build of Keycloak 26.6 | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18572](https://www.cve.org/CVERecord?id=CVE-2026-18572) | 2026-08-02 | Red Hat | Red Hat build of Keycloak 26.6 | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18570](https://www.cve.org/CVERecord?id=CVE-2026-18570) | 2026-08-02 | Red Hat | Red Hat build of Keycloak 26.6 | 5.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18218](https://www.cve.org/CVERecord?id=CVE-2026-18218) | 2026-07-31 | Red Hat | Red Hat build of Keycloak 26.6 | 4.2 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18215](https://www.cve.org/CVERecord?id=CVE-2026-18215) | 2026-07-31 | Red Hat | Red Hat build of Keycloak 26.6 | 6.8 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18214](https://www.cve.org/CVERecord?id=CVE-2026-18214) | 2026-07-31 | Red Hat | Red Hat build of Keycloak 26.6 | 6.8 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18211](https://www.cve.org/CVERecord?id=CVE-2026-18211) | 2026-07-31 | Red Hat | Red Hat Build of Keycloak | 4.2 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18208](https://www.cve.org/CVERecord?id=CVE-2026-18208) | 2026-07-31 | Red Hat | Red Hat Build of Keycloak | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18206](https://www.cve.org/CVERecord?id=CVE-2026-18206) | 2026-07-31 | Red Hat | Red Hat Build of Keycloak | 3.7 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18203](https://www.cve.org/CVERecord?id=CVE-2026-18203) | 2026-07-31 | Red Hat | Red Hat Build of Keycloak | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-58222](https://www.cve.org/CVERecord?id=CVE-2026-58222) | 2026-07-30 | Red Hat | Red Hat Enterprise Linux 10 | 8.8 |  | Red Hat would like to thank Andrew Tridgell (Samba Team), Bin Luo (University of Electronic Science and Technology of China (UESTC)), OpenAI Security Research, and Tristan Madani (Talence Security) for reporting this issue. |
| [CVE-2026-82072](https://www.cve.org/CVERecord?id=CVE-2026-82072) | 2026-07-29 | Google | Chrome | 8.8 |  | OpenAI Codex Security (amyb) Medium: Out of bounds read in V8 (crbug 534416978; https://chromereleases.googleblog.com/2026/07/stable-channel-update-for-desktop_0887107924.html) |
| [CVE-2026-18207](https://www.cve.org/CVERecord?id=CVE-2026-18207) | 2026-07-29 | Red Hat | Red Hat Build of Keycloak | 6.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-18201](https://www.cve.org/CVERecord?id=CVE-2026-18201) | 2026-07-29 | Red Hat | Red Hat build of Keycloak 26.6 | 5.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-17658](https://www.cve.org/CVERecord?id=CVE-2026-17658) | 2026-07-29 | Google | Chrome | 8.8 |  | Duc Nguyen of Calif.io in collaboration with OpenAI Codex Security High: Use after free in V8 (crbug 523030583; https://chromereleases.googleblog.com/2026/07/stable-channel-update-for-desktop_0887107924.html) |
| [CVE-2026-66018](https://www.cve.org/CVERecord?id=CVE-2026-66018) | 2026-07-27 | jfrog | artifactory | 6.5 |  | Khai Tran \| OpenAI |
| [CVE-2026-66015](https://www.cve.org/CVERecord?id=CVE-2026-66015) | 2026-07-27 | jfrog | artifactory | 7.2 |  | Amy Burnett \| OpenAI |
| [CVE-2026-66014](https://www.cve.org/CVERecord?id=CVE-2026-66014) | 2026-07-27 | jfrog | artifactory | 8.8 |  | Amy Burnett \| OpenAI |
| [CVE-2026-65925](https://www.cve.org/CVERecord?id=CVE-2026-65925) | 2026-07-27 | jfrog | artifactory | 6.5 |  | Matthew Bryant \| OpenAI |
| [CVE-2026-65924](https://www.cve.org/CVERecord?id=CVE-2026-65924) | 2026-07-27 | jfrog | artifactory | 6.5 |  | Amy Burnett \| OpenAI |
| [CVE-2026-65923](https://www.cve.org/CVERecord?id=CVE-2026-65923) | 2026-07-27 | jfrog | artifactory | 6.8 |  | Khai Tran \| OpenAI |
| [CVE-2026-65921](https://www.cve.org/CVERecord?id=CVE-2026-65921) | 2026-07-27 | jfrog | artifactory | 8.8 |  | Matthew Bryant \| OpenAI |
| [CVE-2026-65618](https://www.cve.org/CVERecord?id=CVE-2026-65618) | 2026-07-27 | jfrog | artifactory | 6.5 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-65617](https://www.cve.org/CVERecord?id=CVE-2026-65617) | 2026-07-27 | jfrog | artifactory | 8.8 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-65616](https://www.cve.org/CVERecord?id=CVE-2026-65616) | 2026-07-27 | jfrog | artifactory | 8.8 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-42017](https://www.cve.org/CVERecord?id=CVE-2026-42017) | 2026-07-27 | jfrog | artifactory | 8.8 |  | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-42016](https://www.cve.org/CVERecord?id=CVE-2026-42016) | 2026-07-27 | jfrog | artifactory | 8.1 | ✅ | Kostya Kortchinsky \| OpenAI |
| [CVE-2026-16410](https://www.cve.org/CVERecord?id=CVE-2026-16410) | 2026-07-21 | Mozilla | Firefox | 9.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-16409](https://www.cve.org/CVERecord?id=CVE-2026-16409) | 2026-07-21 | Mozilla | Firefox | 7.5 |  | Artur Cygan of Trail of Bits in partnership with OpenAI |
| [CVE-2026-16369](https://www.cve.org/CVERecord?id=CVE-2026-16369) | 2026-07-21 | Mozilla | Firefox | 9.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-16355](https://www.cve.org/CVERecord?id=CVE-2026-16355) | 2026-07-21 | Mozilla | Firefox | 9.8 |  | Amy Burnett of OpenAI |
| [CVE-2026-16108](https://www.cve.org/CVERecord?id=CVE-2026-16108) | 2026-07-17 | Red Hat | Red Hat build of Keycloak 26.6 | 4.3 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16104](https://www.cve.org/CVERecord?id=CVE-2026-16104) | 2026-07-17 | Red Hat | Red Hat build of Keycloak 26.6 | 4.3 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16093](https://www.cve.org/CVERecord?id=CVE-2026-16093) | 2026-07-17 | Red Hat | Red Hat build of Keycloak 26.6 | 5.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16089](https://www.cve.org/CVERecord?id=CVE-2026-16089) | 2026-07-17 | Red Hat | Red Hat build of Keycloak 26.6 | 5.4 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-16072](https://www.cve.org/CVERecord?id=CVE-2026-16072) | 2026-07-17 | Red Hat | Red Hat build of Keycloak 26.6 | 4.9 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-15943](https://www.cve.org/CVERecord?id=CVE-2026-15943) | 2026-07-17 | Red Hat | Red Hat Build of Keycloak | 5.5 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-15945](https://www.cve.org/CVERecord?id=CVE-2026-15945) | 2026-07-16 | Red Hat | Red Hat build of Keycloak 26.6 | 4.3 |  | Red Hat would like to thank Paul Bottinelli (Trail of Bits in collaboration with OpenAI) for reporting this issue. |
| [CVE-2026-11564](https://www.cve.org/CVERecord?id=CVE-2026-11564) | 2026-07-03 | curl | curl | 9.1 |  | Filipe Casal of Trail of Bits in collaboration with OpenAI \| Stefan Eissing |
| [CVE-2026-43745](https://www.cve.org/CVERecord?id=CVE-2026-43745) | 2026-06-29 | Apple | Safari | 6.5 |  | OpenAI Codex Security - Amy Burnett, Khai Tran Credit from Apple security notes (https://support.apple.com/en-us/128070) |
| [CVE-2026-43707](https://www.cve.org/CVERecord?id=CVE-2026-43707) | 2026-06-29 | Apple | Safari | 6.5 |  | stratan (@5tratan) of Almamater Technologies, OpenAI Codex Security - Amy Burnett Credit from Apple security notes (https://support.apple.com/en-us/128070) |
| [CVE-2026-53264](https://www.cve.org/CVERecord?id=CVE-2026-53264) | 2026-06-25 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> \| Tested-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53241](https://www.cve.org/CVERecord?id=CVE-2026-53241) | 2026-06-25 | Linux | Linux | 5.5 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53228](https://www.cve.org/CVERecord?id=CVE-2026-53228) | 2026-06-25 | Linux | Linux | 9.8 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53223](https://www.cve.org/CVERecord?id=CVE-2026-53223) | 2026-06-25 | Linux | Linux | 7.1 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53219](https://www.cve.org/CVERecord?id=CVE-2026-53219) | 2026-06-25 | Linux | Linux | 5.5 |  | Signed-off-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53193](https://www.cve.org/CVERecord?id=CVE-2026-53193) | 2026-06-25 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> \| Tested-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-53192](https://www.cve.org/CVERecord?id=CVE-2026-53192) | 2026-06-25 | Linux | Linux | 7.8 |  | Reported-by: Kyle Zeng <kylebot@openai.com> \| Tested-by: Kyle Zeng <kylebot@openai.com> |
| [CVE-2026-42530](https://www.cve.org/CVERecord?id=CVE-2026-42530) | 2026-06-17 | F5 | NGINX Open Source | 8.1 |  | "F5 acknowledges Trung Nguyen (@everping) of CyStack, Zhenpeng (Leo) Lin (depthfirst), Evan Hellman (@xintenseapple) of Trail of Bits in collaboration with OpenAI, AntAISecurityLab, and Nebula Security (@nebusecurity) for bringing this issue to our attention and following the highest standards of coordinated disclosure." |
| [CVE-2026-49975](https://www.cve.org/CVERecord?id=CVE-2026-49975) | 2026-06-08 | Apache Software Foundation | Apache HTTP Server | 7.5 |  | Quang Luong of Calif.IO in collaboration with OpenAI Codex |
| [CVE-2026-8390](https://www.cve.org/CVERecord?id=CVE-2026-8390) | 2026-05-12 | Mozilla | Firefox | 7.3 |  | OpenAI Preparedness, Bill Demirkapi |
| [CVE-2026-6385](https://www.cve.org/CVERecord?id=CVE-2026-6385) | 2026-04-15 | Red Hat | Lightspeed Core | 6.5 |  | Red Hat would like to thank Quang Luong (Calif.io in collaboration with OpenAI Codex) for reporting this issue. |
| [CVE-2025-35436](https://www.cve.org/CVERecord?id=CVE-2025-35436) | 2025-09-17 | CISA | Thorium | 5.3 |  | , OpenAI Security Research |
| [CVE-2025-35435](https://www.cve.org/CVERecord?id=CVE-2025-35435) | 2025-09-17 | CISA | Thorium | 4.3 |  | , OpenAI Security Research |
| [CVE-2025-35434](https://www.cve.org/CVERecord?id=CVE-2025-35434) | 2025-09-17 | CISA | Thorium | 4.2 |  | , OpenAI Security Research |
| [CVE-2025-35433](https://www.cve.org/CVERecord?id=CVE-2025-35433) | 2025-09-17 | CISA | Thorium | 5.0 |  | , OpenAI Security Research |
| [CVE-2025-35432](https://www.cve.org/CVERecord?id=CVE-2025-35432) | 2025-09-17 | CISA | Thorium | 5.3 |  | , OpenAI Security Research |
| [CVE-2025-35431](https://www.cve.org/CVERecord?id=CVE-2025-35431) | 2025-09-17 | CISA | Thorium | 5.4 |  | , OpenAI Security Research |
| [CVE-2025-35430](https://www.cve.org/CVERecord?id=CVE-2025-35430) | 2025-09-17 | CISA | Thorium | 5.0 |  | , OpenAI Security Research |
<!-- END_CVE_TABLE -->
