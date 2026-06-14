from common.base_module import BaseModule
from nltk.corpus import wordnet
from common.common_constants import ACTION_VERBS,DEPENDENT_WORDS
import re
from config.settings import Settings

class QueryComplexity(BaseModule):
    
    def __init__(self, llm = None):
        super().__init__(llm)
        self.settings=Settings()
        self.action_synonym_map={
           verb: self.get_synonym_check(verb,wordnet.VERB) for verb in ACTION_VERBS
        }
        self.dependency_synonym_map={
           dependent: self.get_synonym_check(dependent) for dependent in DEPENDENT_WORDS
        }
         
    def calculate_query_complexity_score(self, query:str):
        complexity_score=0
        query=query.lower()
        words=re.findall(r"[A-Za-z0-9_]+", query)
        if(len(words)>15):
            complexity_score+=1
        if(len(words)>30):
            complexity_score+=2
            
        response=self.is_word_is_action_verb_or_dependent_word(words)
        action_verb_count=response["ACTION_VERB"]
        dependent_words_count=response["DEPENDENT_WORDS"]
        detected_action=response["DETECTED_ACTION_VERBS"]
        detected_dependencies=response["DETECTED_DEPENDENT_WORDS"]
        
        complexity_score+=action_verb_count*2

        complexity_score+=dependent_words_count*3
        
        return{
            "COMPLEXITY_SCORE":complexity_score,
            "ACTION_VERB":action_verb_count,
            "DEPENDENT_WORDS":dependent_words_count,
            "DETECTED_ACTION_VERBS":list(detected_action),
            "DETECTED_DEPENDENT_WORDS":list(detected_dependencies),
            "REQUIRES_PLANNER":complexity_score>=self.settings.COMPLEXITY_THRESHOLD
            }       
        
        
    def is_word_is_action_verb_or_dependent_word(self,words):
     
        detected_action=set()
        detected_dependencies=set()
        query_synonym_cache={}
        
        for word in words:
            if word not in query_synonym_cache:
                query_synonym_cache[word]=self.get_synonym_check(word)
                
            query_synonyms=query_synonym_cache[word]
            
            for action_name,action_synonym in self.action_synonym_map.items():
                if query_synonyms.intersection(action_synonym):
                    detected_action.add(action_name)
                    break;
            for dependent_name,dependent_synonym in self.dependency_synonym_map.items():
                if query_synonyms.intersection(dependent_synonym):
                    detected_dependencies.add(dependent_name)
                    break;
        return {
            "ACTION_VERB":len(detected_action),
            "DEPENDENT_WORDS":len(detected_dependencies),
            "DETECTED_ACTION_VERBS":list(detected_action),
            "DETECTED_DEPENDENT_WORDS":list(detected_dependencies)
        }
           
    def get_synonym_check(self,word,pos=None):
        synonyms=set()
        for syn in wordnet.synsets(word,pos=pos):
            for synonym in syn.lemmas():
                synonyms.add(synonym.name().lower())
        synonyms.add(word.lower())
        return synonyms
        
        
        
        
    
    