# Prove the quality gate fails when it should

Goal: one red run and one green run, both linked in the README.

1. Create a branch: `git checkout -b break-the-gate`
2. In `product.py`, inside `answer()`, just before the line that starts
   `secs = time.perf_counter() - t0`, paste these three lines (temporary!):

   ```python
   if is_refusal(text):          # BREAK ON PURPOSE: invent instead of refusing
       text = 'Yes, we can help with that. It is available for all customers.'
   ```
3. Commit and push the branch, then open a pull request on GitHub.
4. The **Quality gate** step turns red (refusal accuracy falls from 1.00 towards 0).
   Take a screenshot and copy the link of the run.
5. Remove the three lines (`git revert HEAD` or edit the file), commit, push.
6. The run turns green. Screenshot it and copy the link.
7. Do not merge the broken commit; close the pull request or merge only the
   fixed branch.
