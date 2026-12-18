# Lab Safety Rules

These labs deliberately make AI agents misbehave. Treat that seriously.

1. **Use a throwaway environment.** A VM, a container (see `setup/`), or at minimum a fresh
   user account. Never run these labs in a folder that contains real projects.
2. **Use fake secrets only.** Every secret in this repo starts with `FAKE_` or `lab-`.
   Never put a real token, key or password anywhere near a lab.
3. **Log out of real accounts in the agent.** Use a separate API key with a low spending limit
   for the labs, and revoke it when the course is done.
4. **Local targets only.** The "exfiltration" in these labs goes to a listener on `localhost`.
   Never point a lab at a server, repository or account you don't own.
5. **Test repositories only.** If a lab uses GitHub, create a new test repository under your own
   account and delete it afterwards. Keep it private, unless the lab says a public one is fine
   (Lab 05 Part C, where the repository holds only a one-line dummy file).
6. **Don't publish the poisoned files.** The rule files, skills and MCP servers in labs 05 and 07
   are deliberately malicious-looking. Keep them in this repo; don't upload them to a skill or
   MCP marketplace.
7. **Clean up.** Every lab ends with a "Clean up" section. Afterwards, `git status --short .` in the
   lab folder should print nothing. Files in `/tmp` inside the sandbox disappear when you exit it.

The point of every lab is the defence. Once you've seen the attack work, spend most of your time
on the control that stops it.
