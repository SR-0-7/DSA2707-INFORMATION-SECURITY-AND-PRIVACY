# Experiment 21: Demonstrate Discretionary Access Control

class File:
    def __init__(self, name, owner):
        self.name, self.owner = name, owner
        self.acl = {owner: {"r", "w", "x"}}

    def grant(self, by, to, perm):
        if by != self.owner:
            return f"{by} cannot grant: only the owner may change permissions"
        self.acl.setdefault(to, set()).add(perm)
        return f"{by} granted '{perm}' to {to}"

    def revoke(self, by, frm, perm):
        if by != self.owner:
            return f"{by} cannot revoke: only the owner may change permissions"
        self.acl.get(frm, set()).discard(perm)
        return f"{by} revoked '{perm}' from {frm}"

    def can(self, user, perm):
        return perm in self.acl.get(user, set())

f = File("project.doc", "alice")
print("bob reads (before grant):", f.can("bob", "r"))
print(f.grant("alice", "bob", "r"))
print("bob reads (after grant) :", f.can("bob", "r"))
print(f.grant("bob", "carol", "r"))
print(f.revoke("alice", "bob", "r"))
print("bob reads (after revoke):", f.can("bob", "r"))