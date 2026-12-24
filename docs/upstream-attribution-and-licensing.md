# Upstream attribution, fork relationship and licensing notes

## Upstream project

This project is maintained in the `python-port` branch of the GitHub fork:

- Fork: https://github.com/amirabbasrahimi/BBO
- Original upstream: https://github.com/oykc1234/BBO
- Upstream author-maintained MATLAB source: `Source_code_BBO_MATLAB_VERSION.zip` in the upstream repository
- Research article: Ouyang, K. et al., “Beaver behavior optimizer: A novel metaheuristic algorithm for solar PV parameter identification and engineering problems,” *Journal of Advanced Research*, 84 (2026), 525–555. DOI: https://doi.org/10.1016/j.jare.2025.09.001

The GitHub repository is the source of the original MATLAB implementation identified by the article. The Python implementation is a separate, AI-assisted project-maintainer contribution intended to preserve the released MATLAB implementation's algorithmic structure. It is not the authors' official Python implementation and is not endorsed by the authors unless they explicitly state otherwise.

## Fork layout

- Upstream `main`: retained as the original authors' MATLAB repository branch.
- Fork `python-port`: this project's Python implementation and development history.
- Local Git remote `upstream`: fetches from `https://github.com/oykc1234/BBO.git`; its push URL is deliberately disabled (`DISABLED`) to prevent accidental publication to the authors’ repository.
- Local Git remote `origin` (GitHub fork): `https://github.com/amirabbasrahimi/BBO.git`.

The Python branch does not copy or redistribute the upstream MATLAB ZIP or CEC compiled binaries. Keep the upstream branch intact; do not replace its files with Python project files.

The Python branch preserves the commit history of the earlier standalone Python repository. Its history is independent of upstream `main` (there is no common Git ancestor), while the GitHub repository itself retains the formal fork relationship. This branch is intended as a maintained Python port, not as a pull-request branch back into the authors’ MATLAB repository; do not imply that GitHub can produce a normal upstream PR from this unrelated history.

## License status and scope

At the time this branch was prepared, GitHub's repository metadata reported no recognized license for `oykc1234/BBO`, and the upstream repository had no `LICENSE` file (`GET /repos/oykc1234/BBO/license` returned 404). Therefore:

1. Do not describe the original MATLAB source as MIT-licensed or assume it is freely redistributable.
2. The paper's open-access license (CC BY-NC-ND 4.0) applies to the article, not automatically to the source-code repository.
3. The root `LICENSE` in this Python branch expresses the maintainer's intended MIT terms for original project-authored Python files, benchmark implementations, tests and documentation only. It does not grant rights to upstream MATLAB files, third-party CEC assets, or materials whose rights belong to others.
4. The Python implementation is an AI-assisted port that follows the released MATLAB source's structure. The presence of an MIT file does not resolve every possible derivative-work or authorship question concerning algorithm-specific implementation details. For commercial redistribution or a definitive legal position, obtain permission or clarification from the upstream authors and seek qualified legal advice where needed.
5. No upstream MATLAB archive, CEC MEX binary, or third-party benchmark package is included in this branch's release artifacts.

## Scientific attribution and scope

Cite the original BBO paper for the algorithm. Cite this repository for this Python implementation, its tests, benchmark corrections and experiment results. Do not present the local classical F1–F23 benchmark suite as the CEC 2017 / CEC 2022 evaluation from the paper. See [benchmark validation](benchmark-validation.md) and [MATLAB comparison](matlab-comparison.md).

## Suggested citation

Ouyang, K., Wei, D., Sha, X., Yu, J., Zhao, Y., Qiu, M., Fu, S., Heidari, A. A., & Chen, H. (2026). Beaver behavior optimizer: A novel metaheuristic algorithm for solar PV parameter identification and engineering problems. *Journal of Advanced Research*, 84, 525–555. https://doi.org/10.1016/j.jare.2025.09.001
