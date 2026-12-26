"""Domain-specific fixture verification, not a workflow runner or assessment engine."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
REPLAY = json.loads((ROOT / 'replay.json').read_text())
PACK = json.loads((ROOT / 'pack.json').read_text())
SOURCE = json.loads((ROOT / 'source-verification.json').read_text())
CRITERIA = ['position', 'alignment', 'opening']
STEPS = ['step-%02d' % i for i in range(1, 7)]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def scoped(value, ctx):
    require(value['fictional'] is True and value['context'] == ctx, 'foreign or nonfictional evidence')


def assess(sample, criteria):
    """Only authored observable criteria; no real-world tolerance or qualification."""
    values = sample['observations']
    require(set(values) == {'position_offset', 'alignment_offset', 'opening_usable'}, 'observation fields')
    require(type(values['opening_usable']) is bool, 'opening observation')
    require(all(type(values[k]) is int and values[k] >= 0 for k in ['position_offset', 'alignment_offset']), 'invalid offset')
    events = sample['assistance']
    require(len({e['event_id'] for e in events}) == len(events), 'duplicate event')
    for e in events:
        require(e['kind'] in ['prompt', 'direct_help'] and e['criteria'] and set(e['criteria']) <= set(CRITERIA), 'invalid assistance')
    passes = [values['position_offset'] <= criteria['position_max_offset'],
              values['alignment_offset'] <= criteria['alignment_max_offset'],
              values['opening_usable'] == criteria['opening_required']]
    results = [dict(criterion=k, met=met, assisted=any(k in e['criteria'] for e in events))
               for k, met in zip(CRITERIA, passes)]
    return results, dict(prompt_count=sum(e['kind'] == 'prompt' for e in events),
                         criteria_met_without_help=[r['criterion'] for r in results if r['met'] and not r['assisted']])


def replay(case, stage='final'):
    """Inspect one fixed synthetic evidence chain; no native execution."""
    ctx = case['context']
    criteria = case['initial_state']['criteria']
    guided, old, fresh = (case[k] for k in ('guided', 'original_second', 'fresh_sample'))
    original_note = case['original_note']
    loose, resolution = case['interruption']['evidence'], case['recovery']
    photos = case['photos']
    for item in [criteria, guided, old, original_note, loose, *photos]:
        scoped(item, ctx)
    require(case['classification'] == 'fictional_simulation' and case['initial_state']['completed'] == [], 'fixture initial state')
    require(criteria['agreed_by'] == ['vocational-instructor', 'apprentice'] and criteria['units'] == 'fictional grid units', 'criteria agreement')
    require(guided['kind'] == 'guided' and old['kind'] == 'second' and guided['sample_id'] != old['sample_id'], 'sample identity')
    require(criteria['date'] < guided['date'] < old['date'], 'sequence')
    require(guided['criteria_digest'] == old['criteria_digest'] == digest(criteria), 'criterion revision')
    assess(guided, criteria); assess(old, criteria)
    require(guided['assistance'], 'guided help missing')
    require(original_note['sample_digest'] == digest(old) and original_note['event_ids'] == [e['event_id'] for e in old['assistance']] and original_note['author'] == 'apprentice', 'original note')
    require(loose['revision'] == 1 and loose['status'] == 'held' and loose['guided_digest'] == digest(guided) and loose['original_second_digest'] == digest(old), 'held record')
    require(case['interruption']['before'] == 'step-04' and case['interruption']['pattern'] == 'pattern:M04' and case['interruption']['owner'] == 'apprentice' and case['interruption']['affected'] == 'step-03', 'source interruption')
    require(len(photos) == (3 if fresh else 2), 'snapshot count')
    for sample, photo in zip([guided, old] + ([fresh] if fresh else []), photos):
        scoped(sample, ctx)
        require(photo['type'] == 'authored_fictional_photo_observation_card_not_actual_photo' and photo['sample_digest'] == digest(sample) and photo['sample_id'] == sample['sample_id'] and photo['marking'] == sample['marker'] and photo['captured_on'] == sample['date'], 'snapshot mismatch')
    require(loose['visible_markings'] == [guided['marker'], old['marker']] and loose['snapshot_digests'] == [digest(p) for p in photos[:2]], 'original snapshot references')
    if stage == 'held':
        return dict(completed=STEPS[:2], held=[STEPS[2]], blocked=STEPS[3:])
    scoped(resolution, ctx)
    require(resolution['revision'] == 2 and resolution['previous_digest'] == digest(loose) and resolution['guided_digest'] == digest(guided) and resolution['original_second_digest'] == digest(old), 'retained recovery history')
    require(resolution['reviewer'] == 'vocational-instructor' and resolution['confirmation'] == 'fictional_label_review', 'missing identity guard')
    if guided['marker'] == old['marker']:
        require(fresh is not None and resolution['method'] == 'fresh_separate_sample' and resolution['original_second_status'] == 'identity_unresolved_retained', 'inconclusive original must stay held')
        require(fresh['kind'] == 'fresh_independent' and fresh['sample_id'] not in [guided['sample_id'], old['sample_id']] and fresh['marker'] not in [guided['marker'], old['marker']] and fresh['date'] > old['date'] and fresh['criteria_digest'] == digest(criteria), 'fresh sample not distinct')
        current = fresh
    else:
        require(fresh is None and resolution['method'] == 'unique_snapshot_match' and resolution['original_second_status'] == 'identity_confirmed', 'invalid resolution')
        current = old
    require(resolution['current_digest'] == digest(current) and resolution['confirmed_labels'] == [guided['sample_id'], current['sample_id']] and resolution['visible_markings'] == [guided['marker'], current['marker']] and len(set(resolution['visible_markings'])) == 2 and resolution['snapshot_digests'] == [digest(photos[0]), digest(photos[-1])], 'distinct identity confirmation')
    if stage == 'recovered':
        return dict(completed=STEPS[:3], available=[STEPS[3]], blocked=STEPS[4:])
    note, observation, explanation, record = (case[k] for k in ['reviewed_note','observation','explanation','record'])
    for item in [note, observation, explanation, record]:
        scoped(item, ctx)
    require(note['sample_digest'] == digest(current) and note['event_ids'] == [e['event_id'] for e in current['assistance']] and note['author'] == 'apprentice', 'current assistance note')
    results, measure = assess(current, criteria)
    require(observation['sample_digest'] == digest(current) and observation['criteria_digest'] == digest(criteria) and observation['assistance_note_digest'] == digest(note) and observation['identity_digest'] == digest(resolution), 'observation evidence links')
    require(observation['reviewer'] == 'vocational-instructor' and observation['confirmation'] == 'fictional_observation_review', 'D04 guard')
    require(observation['criteria_results'] == results and observation['prompt_count'] == measure['prompt_count'] and observation['unaided_criteria'] == measure['criteria_met_without_help'], 'incorrect observed measure')
    require(explanation['author'] == 'apprentice' and explanation['confirmation'] == 'fictional_learner_review' and explanation['observation_digest'] == digest(observation) and explanation['sample_id'] == current['sample_id'] and explanation['unaided_criteria'] == measure['criteria_met_without_help'], 'D05 guard')
    require(explanation['goal'] in [r['criterion'] for r in results if not r['met'] or r['assisted']], 'goal not linked to observed need')
    require(record['confirmation'] == 'fictional_instructor_closure' and record['date'] > current['date'] and record['status'] == 'fictional_observation_only', 'D06 guard')
    require(record['guided_digest'] == digest(guided) and record['original_second_digest'] == digest(old) and record['original_second_note_digest'] == digest(original_note) and record['reviewed_sample_digest'] == digest(current) and record['identity_digest'] == digest(resolution) and record['observation_digest'] == digest(observation) and record['explanation_digest'] == digest(explanation) and record['goal'] == explanation['goal'], 'closure evidence')
    second, replacement = (None, measure) if fresh else (measure, None)
    require(record['second_apron_measure'] == second and record['fresh_sample_measure'] == replacement, 'original vs fresh measure')
    require(record['grade'] is None and record['certificate'] is None and record['native_effect'] is False, 'unauthorized effect')
    return dict(completed=STEPS, second_apron_measure=second, fresh_sample_measure=replacement, goal=explanation['goal'])


def example_projection(candidate):
    """Reject any extra field or embedded private content, not merely redact keys."""
    allowed = {'title':'Fictional practice criteria example','criteria':['Position','Alignment','Usable opening'],'instruction':'Keep guided practice separate from independent practice; count prompts separately.'}
    require(candidate == allowed, 'not exact generic example')
    return copy.deepcopy(allowed)


class RehearsalTests(unittest.TestCase):
    def test_native_mapping(self):
        for case, scenario in zip(REPLAY['cases'], PACK['models'][0]['scenarios']):
            for mapping, point, step in zip(SOURCE['decision_mapping'], case['checkpoints'], scenario['steps']):
                self.assertEqual(point['local_step'], mapping['local_step'])
                self.assertEqual(point['pattern'], 'pattern:'+mapping['pattern'])
                self.assertEqual(point['needs'], ['step-'+s[1:] for s in mapping['needs']])
                self.assertEqual(point['guard'], mapping['guard'])
                self.assertEqual(point['role'], mapping['actor'].lower().replace(' ','-'))
                self.assertEqual(step['id'], point['local_step'])
                self.assertEqual(step['scope'], point['scope'])
            self.assertEqual(len(scenario['steps']),6)
    def test_projection(self):
        s = REPLAY['summary_review']
        with self.assertRaises(ValueError):
            example_projection(s['rejected_candidate'])
        self.assertEqual(example_projection(s['clean_candidate']),s['expected_projection'])
        self.assertFalse(s['public_release_authorized'])
    def test_embedded_private_info(self):
        s=copy.deepcopy(REPLAY['summary_review']['clean_candidate'])
        s['instruction']+=' Apprentice received a prompt.'
        with self.assertRaises(ValueError):example_projection(s)
    def test_direct_help_not_prompt_or_unaided(self):
        c=REPLAY['cases'][0]; sample=copy.deepcopy(c['original_second'])
        sample['assistance']=[dict(event_id='help-a',kind='direct_help',criteria=['position','opening'])]
        _,measure=assess(sample,c['initial_state']['criteria'])
        self.assertEqual(measure,dict(prompt_count=0,criteria_met_without_help=['alignment']))
    def test_one_prompt_multiple_criteria(self):
        c=REPLAY['cases'][0]; sample=copy.deepcopy(c['original_second'])
        sample['assistance']=[dict(event_id='prompt-a',kind='prompt',criteria=['position','opening'])]
        _,measure=assess(sample,c['initial_state']['criteria'])
        self.assertEqual(measure,dict(prompt_count=1,criteria_met_without_help=['alignment']))
    def test_duplicate_event(self):
        c=REPLAY['cases'][0]; sample=copy.deepcopy(c['original_second'])
        sample['assistance']*=2
        with self.assertRaises(ValueError):assess(sample,c['initial_state']['criteria'])
    def test_inconclusive_original_not_relabelled(self):
        c=copy.deepcopy(REPLAY['cases'][2]);c['recovery']['method']='unique_snapshot_match'
        with self.assertRaises(ValueError):replay(c)
    def test_fresh_uses_original_id(self):
        c=copy.deepcopy(REPLAY['cases'][2]);c['fresh_sample']['sample_id']=c['original_second']['sample_id']
        with self.assertRaises(ValueError):replay(c)
    def test_original_measure_not_replaced(self):
        c=copy.deepcopy(REPLAY['cases'][2]);c['record']['second_apron_measure']=c['record']['fresh_sample_measure']
        with self.assertRaises(ValueError):replay(c)


def make_case_test(case, stage, expected):
    def test(self):
        self.assertEqual(replay(case,stage),case['expected'][expected])
    return test

def make_mutation_test(case, path, value):
    def test(self):
        clone=copy.deepcopy(case); target=clone
        for key in path[:-1]:target=target[key]
        target[path[-1]]=value
        with self.assertRaises(ValueError):
            replay(clone)
    return test

for case in REPLAY['cases']:
    for stage,key in [('held','before_recovery'),('recovered','after_recovery'),('final','final')]:
        setattr(RehearsalTests,'test_'+case['id']+'_'+stage,make_case_test(case,stage,key))
    for name,path,value in [
        ('foreign_scope',['original_note','context'],'other-context'),
        ('unfictional',['guided','fictional'],False),
        ('photo_revision',['photos',0,'sample_digest'],'0'*64),
        ('tag_unreviewed',['recovery','confirmation'],None),
        ('lost_guided',['recovery','guided_digest'],'0'*64),
        ('wrong_note',['reviewed_note','event_ids'],['fake-event']),
        ('wrong_prompt_count',['observation','prompt_count'],99),
        ('wrong_unaided',['observation','unaided_criteria'],['position','alignment','opening']),
        ('missing_d04',['observation','confirmation'],None),
        ('missing_d05',['explanation','confirmation'],None),
        ('missing_d06',['record','confirmation'],None),
        ('reused_observation',['observation','context'],'other-context'),
        ('fake_credential',['record','certificate'],'fictional certificate'),
        ('effect',['record','native_effect'],True),
        ('changed_criteria',['initial_state','criteria','position_max_offset'],99)]:
        setattr(RehearsalTests,'test_'+case['id']+'_'+name,make_mutation_test(case,path,value))

if __name__ == '__main__':
    unittest.main(verbosity=2)
