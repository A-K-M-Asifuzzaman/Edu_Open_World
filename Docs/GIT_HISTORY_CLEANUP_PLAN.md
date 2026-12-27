# Git history: leftover access code and how to remove it

27 December 2026. **Status: not resolved. The code is still in Git history. The cleanup has been rehearsed on a throwaway copy, never on this repository.** The value itself is deliberately not shown here.

## What was found

| Question | Answer |
|---|---|
| What is it? | `SecurityToken` in `Config/DefaultEngine.ini`, used by Unreal's Android File Server plugin |
| Where did it come from? | Unreal generated it automatically (a random 32-character identifier). Nobody typed it in |
| What does it protect? | A file server that Unreal can place inside Android test builds. A computer must present the code to read or change the app's files on the phone |
| Is it linked to an account? | No. It gives no access to Epic, Google, GitHub or any cloud service |
| Is it live? | No sign of it. The project contains no Android build, so there is no app that would accept it |
| Is it a secret? | Yes, but a narrow one. It would matter only if an Android build were made with this same code |
| Where is it now? | In commits `029de73` and `5d3046e`, on all three branches. It is blank in the current files |
| Has it left this computer? | Not through Git: the repository has no remote. Other backups or copies were not checked. The rehearsal below left one extra copy in a temporary folder on this Mac |

**Other credentials:** none found. Every tracked text file in every commit was searched for common key formats, private keys, and `password`, `secret`, `token` or `key` assignments. File names were checked too. Pattern searches can miss unusual formats, and Unreal's binary assets were not searched.

## Already done

- The code is blank and the plugin is switched off, including its network access.
- Turning the plugin off is what makes a blank code safe. With the plugin on, a blank code means no code is required.

## Rotation

Nothing needs revoking. If you ever want Android file transfer, enable the plugin and set the code to `[AUTO]`. Unreal then creates a new one. Never reuse the old value, and keep the new one out of Git.

## Cleanup plan, for approval

This replaces the code with a blank in every commit. The work happens in a separate copy, so the original stays untouched until you accept the result.

1. **Back up.** Save the whole repository, including its large files, to one dated folder outside the project. Check that the backup opens.
2. **Clean a copy.** Make a fresh clone and run `git filter-repo --replace-text` on it, with a rule that matches the setting's name. The value never needs to be typed or shown.
3. **Check the copy.** Search every commit for the code. Compare each commit with its original: only that one line may differ. Confirm the large files are all present.
4. **You decide.** Only after your second yes does the cleaned history replace the original `.git` folder.
5. **Test.** Open the project, load all three maps, and check `git status`.
6. **Keep or delete the backup.** The backup still contains the code. Store it privately, and delete it only when you say so.

**What changes for you:** every commit gets a new ID, so the IDs written in older notes will no longer match. File contents, branches and dates stay the same.

**To undo:** put the backed-up `.git` folder back.

**Rehearsal, 27 December 2026.** Steps 2 and 3 were run on a throwaway copy of the two older commits. In each commit exactly one line changed, in `Config/DefaultEngine.ini`, and no stored object still contained the code. Large files and opening the cleaned project in Unreal were not part of the rehearsal.

The rehearsal folder still exists and contains an uncleaned copy, `orig.git`. Delete the folder by hand: `/private/tmp/claude-501/s/258754238479/scratchpad/rehearsal`. It is in temporary storage.

Tested commands, run in the copy only. The rule file holds this one line:

```
regex:(?m)^SecurityToken=[0-9A-Za-z]+==>SecurityToken=
```

```
git filter-repo --force --replace-text rule.txt
```

## If you do nothing

That is acceptable while the repository stays private on this computer. **Do not push it anywhere, even to a private GitHub repository, until the cleanup is done.**
