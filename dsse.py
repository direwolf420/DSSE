from pydriller import Repository
import re

commit_names = ["CAMEL-180","CAMEL-321","CAMEL-1818","CAMEL-3214","CAMEL-18065"]
regex = re.compile(r'CAMEL-[0-9]*')

print("collecting info for commits:")
print(commit_names)
print("---------")

#Bug: does not find several commits such as for CAMEL-321

issue_to_commit = {}

#Bug: It would not correctly finish cloning the repository if provided with the URL
#so this refers to the locally cloned repo instead
repo_dir = "C:\\Users\\PC\\Documents\\camel"
for commit in Repository(repo_dir).traverse_commits():
    for match in regex.findall(commit.msg):
        if match in commit_names:
            issue_to_commit[match] = commit
            print(match + ": ")
            print(commit.msg)
            print("---------")
            
totalcommits = len(issue_to_commit)

totalfiles = 0
dmm = 0
for commit in issue_to_commit.values():
   totalfiles += len(commit.modified_files)
   dmm += commit.dmm_unit_complexity + commit.dmm_unit_interfacing + commit.dmm_unit_size
  
print("Total commits analyzed: " + str(totalcommits))
print("Average number of files changed: " + str(totalfiles / totalcommits))
print("Average DMM metrics: " + str(dmm / totalcommits))
