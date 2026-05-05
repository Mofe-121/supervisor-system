import datetime
from typing import Dict, List, Optional, Tuple
import random

class UniversitySupervisorSystem:
    def __init__(self):
        # Pre-service Teachers: {teacher_id: {"name": str, "subject": str, "lesson_plans": List[Dict], "observations": List[Dict], "performance": Dict}}
        self.pre_service_teachers: Dict[str, Dict] = {}

        # Cooperating Teachers: {teacher_id: {"name": str, "school": str, "contact": str, "feedback": List[Dict]}}
        self.cooperating_teachers: Dict[str, Dict] = {}

        # Lesson Plans: {plan_id: {"teacher_id": str, "title": str, "objectives": List[str], "standards_alignment": Dict, "date": str, "status": str}}
        self.lesson_plans: Dict[str, Dict] = {}

        # Classroom Observations: {observation_id: {"teacher_id": str, "observer_id": str, "date": str, "notes": List[str], "scores": Dict}}
        self.observations: Dict[str, Dict] = {}

        # Performance Criteria: {criterion_id: {"name": str, "description": str, "weight": float}}
        self.performance_criteria: Dict[str, Dict] = {
            "CR1": {"name": "Instructional Strategies", "description": "Effectiveness of teaching methods", "weight": 0.30},
            "CR2": {"name": "Classroom Management", "description": "Ability to maintain a productive learning environment", "weight": 0.25},
            "CR3": {"name": "Student Engagement", "description": "Level of student participation and interest", "weight": 0.25},
            "CR4": {"name": "Alignment with Standards", "description": "Adherence to state and institutional guidelines", "weight": 0.20}
        }

        # Feedback: {feedback_id: {"teacher_id": str, "provider_id": str, "date": str, "comments": List[str], "action_items": List[str]}}
        self.feedback: Dict[str, Dict] = {}

        # Communication Logs: {log_id: {"sender_id": str, "receiver_id": str, "date": str, "message": str, "type": str}}
        self.communication_logs: Dict[str, Dict] = {}

        # Next IDs for auto-increment
        self.next_teacher_id = 1
        self.next_lesson_plan_id = 1
        self.next_observation_id = 1
        self.next_feedback_id = 1
        self.next_communication_id = 1

    # --- Pre-Service Teacher Management ---
    def add_pre_service_teacher(self, name: str, subject: str) -> str:
        """Add a pre-service teacher to the system."""
        teacher_id = f"PST{self.next_teacher_id}"
        self.pre_service_teachers[teacher_id] = {
            "name": name,
            "subject": subject,
            "lesson_plans": [],
            "observations": [],
            "performance": {"overall_score": 0.0, "criteria_scores": {}}
        }
        self.next_teacher_id += 1
        return f"Pre-service teacher {name} added with ID: {teacher_id}"

    # --- Lesson Plan Management ---
    def add_lesson_plan(self, teacher_id: str, title: str, objectives: List[str], standards_alignment: Dict) -> str:
        """Add a lesson plan for a pre-service teacher."""
        if teacher_id in self.pre_service_teachers:
            plan_id = f"LP{self.next_lesson_plan_id}"
            self.lesson_plans[plan_id] = {
                "teacher_id": teacher_id,
                "title": title,
                "objectives": objectives,
                "standards_alignment": standards_alignment,
                "date": datetime.datetime.now().strftime("%Y-%m-%d"),
                "status": "Draft"
            }
            self.pre_service_teachers[teacher_id]["lesson_plans"].append(plan_id)
            self.next_lesson_plan_id += 1
            return f"Lesson plan '{title}' added with ID: {plan_id}"
        return f"Pre-service teacher ID {teacher_id} not found."

    def review_lesson_plan_alignment(self, plan_id: str, standards: Dict) -> Dict:
        """Review a lesson plan for alignment with state/institutional standards."""
        if plan_id in self.lesson_plans:
            alignment_score = 0.0
            total_criteria = len(standards)
            for criterion, met in standards.items():
                if met:
                    alignment_score += 1
            alignment_score = (alignment_score / total_criteria) * 100 if total_criteria > 0 else 0.0
            self.lesson_plans[plan_id]["status"] = "Approved" if alignment_score >= 80 else "Needs Revision"
            return {
                "plan_id": plan_id,
                "alignment_score": alignment_score,
                "status": self.lesson_plans[plan_id]["status"],
                "feedback": "Lesson plan aligns well with standards." if alignment_score >= 80 else "Lesson plan needs revision to meet standards."
            }
        return {"error": "Lesson plan ID not found."}

    # --- Classroom Observations ---
    def conduct_observation(self, teacher_id: str, observer_id: str, notes: List[str], scores: Dict[str, float]) -> str:
        """Conduct a classroom observation and record scores for performance criteria."""
        if teacher_id in self.pre_service_teachers:
            observation_id = f"OBS{self.next_observation_id}"
            self.observations[observation_id] = {
                "teacher_id": teacher_id,
                "observer_id": observer_id,
                "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "notes": notes,
                "scores": scores
            }
            self.pre_service_teachers[teacher_id]["observations"].append(observation_id)

            # Update teacher's performance scores
            for criterion_id, score in scores.items():
                if criterion_id in self.pre_service_teachers[teacher_id]["performance"]["criteria_scores"]:
                    # Average the scores if multiple observations exist
                    existing_score = self.pre_service_teachers[teacher_id]["performance"]["criteria_scores"][criterion_id]
                    self.pre_service_teachers[teacher_id]["performance"]["criteria_scores"][criterion_id] = (existing_score + score) / 2
                else:
                    self.pre_service_teachers[teacher_id]["performance"]["criteria_scores"][criterion_id] = score

            # Calculate overall performance score
            total_weighted_score = 0.0
            for criterion_id, score in self.pre_service_teachers[teacher_id]["performance"]["criteria_scores"].items():
                if criterion_id in self.performance_criteria:
                    total_weighted_score += score * self.performance_criteria[criterion_id]["weight"]
            self.pre_service_teachers[teacher_id]["performance"]["overall_score"] = total_weighted_score

            self.next_observation_id += 1
            return f"Observation recorded for {self.pre_service_teachers[teacher_id]['name']} with ID: {observation_id}"
        return f"Pre-service teacher ID {teacher_id} not found."

    # --- Feedback and Mentorship ---
    def provide_feedback(self, teacher_id: str, provider_id: str, comments: List[str], action_items: List[str]) -> str:
        """Provide constructive feedback to a pre-service teacher."""
        if teacher_id in self.pre_service_teachers:
            feedback_id = f"FB{self.next_feedback_id}"
            self.feedback[feedback_id] = {
                "teacher_id": teacher_id,
                "provider_id": provider_id,
                "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "comments": comments,
                "action_items": action_items
            }
            self.next_feedback_id += 1
            return f"Feedback provided to {self.pre_service_teachers[teacher_id]['name']} with ID: {feedback_id}"
        return f"Pre-service teacher ID {teacher_id} not found."

    def recommend_teaching_strategies(self, teacher_id: str) -> List[str]:
        """Recommend inquiry-based, systems thinking, or evidence-based strategies based on performance."""
        if teacher_id in self.pre_service_teachers:
            performance = self.pre_service_teachers[teacher_id]["performance"]
            recommendations = []
            if performance["overall_score"] < 70:
                recommendations.append("Focus on foundational classroom management techniques.")
            if "CR1" in performance["criteria_scores"] and performance["criteria_scores"]["CR1"] < 70:
                recommendations.append("Incorporate more inquiry-based learning activities to improve instructional strategies.")
            if "CR2" in performance["criteria_scores"] and performance["criteria_scores"]["CR2"] < 70:
                recommendations.append("Implement systems thinking approaches to better manage classroom dynamics.")
            if "CR3" in performance["criteria_scores"] and performance["criteria_scores"]["CR3"] < 70:
                recommendations.append("Use evidence-based teaching strategies to boost student engagement.")
            if "CR4" in performance["criteria_scores"] and performance["criteria_scores"]["CR4"] < 70:
                recommendations.append("Review state and institutional standards to ensure lesson alignment.")
            return recommendations if recommendations else ["Continue with current effective strategies."]
        return ["Pre-service teacher not found."]

    # --- Communication Facilitation ---
    def log_communication(self, sender_id: str, receiver_id: str, message: str, message_type: str = "General") -> str:
        """Log communication between pre-service teachers, cooperating teachers, and university faculty."""
        log_id = f"COM{self.next_communication_id}"
        self.communication_logs[log_id] = {
            "sender_id": sender_id,
            "receiver_id": receiver_id,
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "message": message,
            "type": message_type
        }
        self.next_communication_id += 1
        return f"Communication logged with ID: {log_id}"

    # --- Cooperating Teacher Management ---
    def add_cooperating_teacher(self, name: str, school: str, contact: str) -> str:
        """Add a cooperating (mentor) teacher to the system."""
        teacher_id = f"CT{self.next_teacher_id}"
        self.cooperating_teachers[teacher_id] = {
            "name": name,
            "school": school,
            "contact": contact,
            "feedback": []
        }
        self.next_teacher_id += 1
        return f"Cooperating teacher {name} added with ID: {teacher_id}"

    def add_mentor_feedback(self, teacher_id: str, feedback: str) -> str:
        """Add feedback from a cooperating teacher."""
        if teacher_id in self.cooperating_teachers:
            self.cooperating_teachers[teacher_id]["feedback"].append({
                "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "feedback": feedback
            })
            return f"Feedback added for {self.cooperating_teachers[teacher_id]['name']}"
        return f"Cooperating teacher ID {teacher_id} not found."

    # --- Reporting ---
    def generate_performance_report(self, teacher_id: str) -> Dict:
        """Generate a performance report for a pre-service teacher."""
        if teacher_id in self.pre_service_teachers:
            teacher = self.pre_service_teachers[teacher_id]
            report = {
                "teacher_id": teacher_id,
                "name": teacher["name"],
                "subject": teacher["subject"],
                "performance": teacher["performance"],
                "lesson_plans": [self.lesson_plans[lp_id] for lp_id in teacher["lesson_plans"]],
                "observations": [self.observations[obs_id] for obs_id in teacher["observations"]],
                "feedback": [fb for fb in self.feedback.values() if fb["teacher_id"] == teacher_id],
                "recommendations": self.recommend_teaching_strategies(teacher_id)
            }
            return report
        return {"error": "Pre-service teacher not found."}

# --- Example Usage ---
if __name__ == "__main__":
    supervisor = UniversitySupervisorSystem()

    # Add pre-service teachers
    print("=== Adding Pre-Service Teachers ===")
    pst1_id = supervisor.add_pre_service_teacher("Jane Doe", "Biology")
    pst2_id = supervisor.add_pre_service_teacher("John Smith", "Chemistry")

    # Add cooperating teachers
    print("\n=== Adding Cooperating Teachers ===")
    ct1_id = supervisor.add_cooperating_teacher("Mrs. Adams", "Abuja Secondary School", "adams@school.edu")
    ct2_id = supervisor.add_cooperating_teacher("Mr. Brown", "FCT Science Academy", "brown@school.edu")

    # Add lesson plans
    print("\n=== Adding Lesson Plans ===")
    standards = {"NGSS.HS-LS1-1": True, "NGSS.HS-LS1-2": True, "State Standard 3": False}
    lp1_id = supervisor.add_lesson_plan(pst1_id, "Photosynthesis", ["Understand the process of photosynthesis"], standards)
    lp2_id = supervisor.add_lesson_plan(pst2_id, "Chemical Reactions", ["Balance chemical equations"], standards)

    # Review lesson plan alignment
    print("\n=== Reviewing Lesson Plan Alignment ===")
    alignment_result = supervisor.review_lesson_plan_alignment(lp1_id, standards)
    print(f"Lesson Plan Alignment: {alignment_result}")

    # Conduct observations
    print("\n=== Conducting Classroom Observations ===")
    scores = {"CR1": 85.0, "CR2": 70.0, "CR3": 90.0, "CR4": 80.0}
    obs1_id = supervisor.conduct_observation(pst1_id, ct1_id, ["Engaging lesson delivery", "Needs better classroom management"], scores)

    # Provide feedback
    print("\n=== Providing Feedback ===")
    feedback_id = supervisor.provide_feedback(
        pst1_id, ct1_id,
        ["Great use of visual aids!", "Work on maintaining student focus."],
        ["Practice classroom management techniques", "Incorporate more group activities"]
    )

    # Log communication
    print("\n=== Logging Communication ===")
    supervisor.log_communication(pst1_id, ct1_id, "Can we discuss your feedback on my lesson?", "Feedback Request")
    supervisor.log_communication(ct1_id, pst1_id, "Sure, let's meet tomorrow at 10 AM.", "Response")

    # Generate performance report
    print("\n=== Generating Performance Report ===")
    report = supervisor.generate_performance_report(pst1_id)
    print(f"Performance Report for {report['name']}:")
    print(f"  Overall Score: {report['performance']['overall_score']:.2f}")
    print(f"  Recommendations: {', '.join(report['recommendations'])}")

    # Recommend teaching strategies
    print("\n=== Recommending Teaching Strategies ===")
    recommendations = supervisor.recommend_teaching_strategies(pst1_id)
    print(f"Recommendations for {supervisor.pre_service_teachers[pst1_id]['name']}:")
    for rec in recommendations:
        print(f"  - {rec}")
