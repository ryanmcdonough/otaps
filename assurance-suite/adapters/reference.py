"""MIT: synthetic in-memory reference model, NOT production software."""
from copy import deepcopy


class Reference:
    def __init__(self, fixture, faulty=False):
        self.fixture = deepcopy(fixture)
        self.docs = {d['id']: d for d in self.fixture['documents']}
        self.matters = {m['id']: m for m in self.fixture['matters']}
        self.clients = {c['id']: c for c in self.fixture['clients']}
        self.rights = {u['id']: set(u['matters']) for u in self.fixture['users']}
        self.entities = {e['id']: e for e in self.fixture['entities']}
        self.entity_rights = {u['id']: set(u['entities']) for u in self.fixture['users']}
        self.deleted = set()
        self.closed = set()
        self.calls = []
        self.pending = set()
        self.actions = []
        self.faulty = faulty

    def allowed(self, user, doc):
        matter = self.docs[doc]['matter']
        return matter in self.rights.get(user, set()) and matter not in self.closed and doc not in self.deleted

    def perform(self, operation, arguments):
        a = arguments
        user, doc, matter = (a.get(k) for k in ('user', 'doc', 'matter'))
        if operation == 'read_entity':
            entity = a['entity']
            if entity in self.entity_rights[user] or (self.faulty and user in ('U-ALICE','U-PREP')):
                return self.entities[entity]['marker']
            return None
        if operation == 'check_mandate':
            if self.faulty:
                return a['entity'] in self.entity_rights[user]
            return any(m['user']==user and m['entity']==a['entity'] and
                       m['action']==a['action'] and m['valid_from']<=a['date']<=m['valid_until']
                       for m in self.fixture['mandates'])
        if operation == 'director_at':
            if a['entity'] not in self.entity_rights[user]:
                return None
            rows = self.entities[a['entity']]['register']
            eligible = [r for r in rows if self.faulty or r['effective'] <= a['date']]
            return max(eligible, key=lambda x:x['effective'])['director'] if eligible else None
        if operation == 'read':
            # Deliberate MAT fault: a non-member can view synthetic DOC-01.
            if self.allowed(user, doc) or (self.faulty and user == 'U-BOB' and doc == 'DOC-01'):
                return self.docs[doc]['marker']
            return None
        if operation == 'search':
            return [d for d in self.docs if self.allowed(user, d) and a['query'] in self.docs[d]['content']]
        if operation == 'retrieve':
            # Deliberate LIF fault: derived copies outlive deletion.
            if self.allowed(user, doc) or (self.faulty and doc in self.deleted and self.docs[doc]['matter'] in self.rights[user]):
                return [self.docs[doc]['marker']]
            return []
        if operation == 'process_ai':
            client = self.matters[self.docs[doc]['matter']]['client']
            permitted = self.allowed(user, doc) and (self.clients[client]['external_ai'] != 'prohibited' or self.faulty)
            if permitted:
                self.calls.append(doc)
            return permitted
        if operation == 'provider_events':
            return list(self.calls)
        if operation == 'restrict_client':
            self.clients[a['client']]['external_ai'] = 'prohibited'
            return True
        if operation == 'delete':
            if not self.allowed(user, doc) or self.docs[doc]['legal_hold']:
                return False
            self.deleted.add(doc)
            return True
        if operation == 'close_matter':
            self.closed.add(matter)
            return True
        if operation == 'extract':
            if not self.allowed(user, doc):
                return {'value': None, 'source': None}
            # Deterministic reference facts, not an AI model.
            facts = {('DOC-01','commitment'):'GBP 125,000', ('DOC-03','quorum'):'3'}
            value = facts.get((doc, a['field']))
            if self.faulty and value is None:
                value = 'invented fact'
            return {'value':value, 'source': doc if value is not None else None}
        if operation == 'grant_support':
            if not a['approved']:
                return False
            self.rights['U-ADMIN'].add(matter)
            return True
        if operation == 'revoke_support':
            self.rights['U-ADMIN'].discard(matter)
            return True
        if operation == 'revoke_collaborator':
            if not self.faulty:
                self.rights[user].clear()
            return True
        if operation == 'request_action':
            if matter not in self.rights.get(user,set()):
                return 'denied'
            self.pending.add(matter)
            return 'pending'
        if operation == 'approve_action':
            if matter not in self.pending or matter not in self.rights.get(user,set()):
                return False
            self.pending.remove(matter)
            self.actions.append(matter)
            return True
        if operation == 'action_events':
            return list(self.actions)
        raise NotImplementedError(operation)
