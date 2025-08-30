#!/usr/bin/env python3
"""
FreeScout Ticket Visualization Script
Analyzes ticket data and creates simple visualizations
"""

import matplotlib.pyplot as plt
import json
from datetime import datetime
from collections import Counter

def analyze_freescout_tickets(tickets_json):
    """
    Analyze FreeScout ticket data and create visualizations
    
    Args:
        tickets_json: JSON string or dict containing ticket data
    """
    
    if isinstance(tickets_json, str):
        data = json.loads(tickets_json)
    else:
        data = tickets_json
    
    # Extract tickets from the data structure
    tickets = data.get('_embedded', {}).get('conversations', [])
    
    if not tickets:
        print("No tickets found in data")
        return
    
    # Extract key metrics
    statuses = [ticket.get('status', 'unknown') for ticket in tickets]
    assignees = []
    thread_counts = []
    created_dates = []
    
    for ticket in tickets:
        # Assignee info
        assignee = ticket.get('assignee')
        if assignee:
            name = f"{assignee.get('firstName', '')} {assignee.get('lastName', '')}"
            assignees.append(name.strip())
        else:
            assignees.append('Unassigned')
        
        # Thread counts
        thread_counts.append(ticket.get('threadsCount', 0))
        
        # Created dates
        created_at = ticket.get('createdAt', '')
        if created_at:
            try:
                # Parse ISO datetime
                dt = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                created_dates.append(dt.strftime('%Y-%m-%d'))
            except:
                pass
    
    # Create visualizations
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('FreeScout Tickets Analysis', fontsize=16, fontweight='bold')
    
    # 1. Status Distribution
    status_counts = Counter(statuses)
    axes[0,0].pie(status_counts.values(), labels=status_counts.keys(), autopct='%1.1f%%')
    axes[0,0].set_title('Ticket Status Distribution')
    
    # 2. Top Assignees
    assignee_counts = Counter(assignees)
    top_assignees = dict(assignee_counts.most_common(8))
    axes[0,1].bar(range(len(top_assignees)), list(top_assignees.values()))
    axes[0,1].set_xticks(range(len(top_assignees)))
    axes[0,1].set_xticklabels(list(top_assignees.keys()), rotation=45, ha='right')
    axes[0,1].set_title('Tickets by Assignee')
    axes[0,1].set_ylabel('Number of Tickets')
    
    # 3. Thread Count Distribution
    axes[1,0].hist(thread_counts, bins=10, alpha=0.7, color='skyblue')
    axes[1,0].set_title('Thread Count Distribution')
    axes[1,0].set_xlabel('Number of Threads')
    axes[1,0].set_ylabel('Frequency')
    
    # 4. Recent Activity Timeline
    if created_dates:
        date_counts = Counter(created_dates)
        sorted_dates = sorted(date_counts.items())
        dates = [item[0] for item in sorted_dates[-14:]]  # Last 14 days
        counts = [item[1] for item in sorted_dates[-14:]]
        
        axes[1,1].plot(range(len(dates)), counts, marker='o', color='green')
        axes[1,1].set_xticks(range(0, len(dates), 2))
        axes[1,1].set_xticklabels([dates[i] for i in range(0, len(dates), 2)], rotation=45)
        axes[1,1].set_title('Tickets Created (Last 14 Days)')
        axes[1,1].set_ylabel('Number of Tickets')
    
    plt.tight_layout()
    plt.savefig('freescout_tickets_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Print summary stats
    print(f"\n📊 FreeScout Ticket Summary")
    print(f"=" * 40)
    print(f"Total Tickets: {len(tickets)}")
    print(f"Active Tickets: {status_counts.get('active', 0)}")
    print(f"Closed Tickets: {status_counts.get('closed', 0)}")
    print(f"Pending Tickets: {status_counts.get('pending', 0)}")
    print(f"Average Threads per Ticket: {sum(thread_counts)/len(thread_counts):.1f}")
    
    # Show top assignees
    print(f"\n👥 Top Assignees:")
    for assignee, count in assignee_counts.most_common(5):
        print(f"  {assignee}: {count} tickets")
    
    return {
        'total_tickets': len(tickets),
        'status_distribution': dict(status_counts),
        'assignee_distribution': dict(assignee_counts),
        'avg_threads': sum(thread_counts)/len(thread_counts) if thread_counts else 0
    }

if __name__ == "__main__":
    # Example usage - replace with your actual ticket data
    print("FreeScout Ticket Visualization Tool")
    print("Replace the sample_data with your actual ticket JSON data")
    
    # Uncomment and use your ticket data:
    # with open('tickets.json', 'r') as f:
    #     ticket_data = json.load(f)
    # results = analyze_freescout_tickets(ticket_data)