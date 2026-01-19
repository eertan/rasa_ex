from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionDefineGrain(Action):
    def name(self) -> Text:
        return "action_define_grain"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # LOGIC: Heuristic to determine grain based on user input or uploaded columns
        # For this demo, we mock it based on simple keywords or default to 'single_id'
        user_text = tracker.latest_message.get('text', '').lower()
        
        if "time" in user_text or "date" in user_text:
            grain = "temporal"
        elif "user" in user_text and "item" in user_text:
            grain = "composite"
        else:
            grain = "single_id"
            
        dispatcher.utter_message(text=f"Detected data grain: {grain}")
        return [SlotSet("grain_type", grain)]

class ActionProposeTarget(Action):
    def name(self) -> Text:
        return "action_propose_target"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        use_case = tracker.get_slot("use_case")
        
        # LOGIC: Mapping use cases to common target columns
        suggestions = {
            "churn": "is_churned",
            "ltv": "total_spend_next_12m",
            "segmentation": "cluster_id", 
            "nba": "next_product_buy"
        }
        
        suggested_target = suggestions.get(use_case, "target_variable")
        return [SlotSet("suggested_target", suggested_target)]

class ActionAuditData(Action):
    def name(self) -> Text:
        return "action_audit_data"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # LOGIC: In a real app, this would check a pandas DataFrame
        # Here we simulate random findings for the demo flow
        import random
        statuses = ["pass", "leakage", "sparsity"]
        # weighted random to make 'pass' more likely
        status = random.choices(statuses, weights=[0.6, 0.2, 0.2], k=1)[0]
        
        if status == "leakage":
            dispatcher.utter_message(text="I found columns that look like they contain future information (Data Leakage).")
        elif status == "sparsity":
            dispatcher.utter_message(text="The data is very sparse (mostly zeros or nulls).")
        else:
            dispatcher.utter_message(text="Data audit passed. Quality looks good.")
            
        return [SlotSet("audit_status", status)]

class ActionAutoFeatureEng(Action):
    def name(self) -> Text:
        return "action_auto_feature_eng"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        dispatcher.utter_message(text="Running auto-feature engineering: Imputing nulls, scaling numeric values, and creating lags...")
        return []

class ActionSelectModelArchitecture(Action):
    def name(self) -> Text:
        return "action_select_model_architecture"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        # LOGIC: Check data size (mocked here)
        data_rows = 50000 # Mock value
        
        if data_rows < 10000:
            model_type = "Linear/Tree"
            msg = "Data is small (<10k rows). Using XGBoost/LightGBM for efficiency."
        else:
            model_type = "DeepLearning"
            msg = "Data is large. Enabling Neural Network search space."
            
        dispatcher.utter_message(text=msg)
        return [SlotSet("model_arch", model_type)]

class ActionExecuteAutoMLPipeline(Action):
    def name(self) -> Text:
        return "action_execute_automl_pipeline"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        dispatcher.utter_message(text="🚀 Launching AutoML Pipeline... Training models...")
        
        # Mocking a performance metric result
        import random
        metric = round(random.uniform(0.5, 0.95), 2)
        threshold = 0.70
        
        dispatcher.utter_message(text=f"Pipeline finished. Best model AUC: {metric} (Threshold: {threshold})")
        
        return [SlotSet("performance_metric", metric), SlotSet("threshold", threshold)]
