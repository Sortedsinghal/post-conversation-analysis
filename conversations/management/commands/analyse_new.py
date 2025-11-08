from django.core.management.base import BaseCommand
from conversations.models import Conversation, ConversationAnalysis
from conversations.analysis import compute_scores

class Command(BaseCommand):
    help = 'Analyse all new conversations that have no analysis yet.'

    def handle(self, *args, **options):
        new_convs = Conversation.objects.filter(analysis__isnull=True)
        count = 0

        for conv in new_convs:
            messages = [{'sender': m.sender, 'message': m.text} for m in conv.messages.all().order_by('timestamp')]
            scores = compute_scores(messages)

            ConversationAnalysis.objects.create(
                conversation=conv,
                clarity_score=scores['clarity_score'],
                relevance_score=scores['relevance_score'],
                accuracy_score=scores['accuracy_score'],
                completeness_score=scores['completeness_score'],
                sentiment=scores['sentiment'],
                empathy_score=scores['empathy_score'],
                response_time_avg=scores['response_time_avg'],
                resolution=scores['resolution'],
                escalation=scores['escalation'],
                fallback_count=scores['fallback_count'],
                overall_score=scores['overall_score'],
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f'Analysed {count} new conversation(s).'))
