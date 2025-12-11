import firebase_admin
from firebase_admin import credentials, firestore
import csv
import sys
from datetime import datetime


def init_firebase(credentials_path='serviceAccountKey.json'):
    try:
        cred = credentials.Certificate(credentials_path)
        firebase_admin.initialize_app(cred)
        return firestore.client()
    except FileNotFoundError:
        print(f"Error: {credentials_path} not found.")
        print("Download your service account key from Firebase Console:")
        print("  Project Settings > Service Accounts > Generate new private key")
        sys.exit(1)


def export_to_csv(db, collection_name='submissions', output_file='study_data.csv'):    
    docs = db.collection(collection_name).stream()
    rows = []
    
    for doc in docs:
        data = doc.to_dict()
        
        # Flatten the nested likertResponses
        likert = data.get('likertResponses', {})
        
        # Handle timestamp
        ts = data.get('timestamp')
        if hasattr(ts, 'isoformat'):
            ts = ts.isoformat()
        elif ts is not None:
            ts = str(ts)
        
        row = {
            'docId': doc.id,
            'questionId': data.get('questionId', ''),
            'language': data.get('language', ''),
            'originalCode': data.get('originalCode', ''),
            'modifiedCode': data.get('modifiedCode', ''),
            'timeSeconds': data.get('timeSeconds', ''),
            'likert_understanding': likert.get('understanding', ''),
            'likert_helpfulness': likert.get('helpfulness', ''),
            'likert_actionable': likert.get('actionable', ''),
            'languageFamiliarity': data.get('languageFamiliarity', ''),
            'timestamp': ts or '',
            'userAgent': data.get('userAgent', ''),
        }
        rows.append(row)
    
    if not rows:
        print("No documents found in collection.")
        return 0
    
    # Write CSV
    fieldnames = rows[0].keys()
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"Exported {len(rows)} records to {output_file}")
    return len(rows)


if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='Export Firestore data to CSV')
    parser.add_argument('--credentials', default='serviceAccountKey.json',
                        help='Path to Firebase service account key JSON')
    parser.add_argument('--collection', default='submissions',
                        help='Firestore collection name (default: submissions)')
    parser.add_argument('--output', default='study_data.csv',
                        help='Output CSV filename (default: study_data.csv)')
    
    args = parser.parse_args()
    
    db = init_firebase(args.credentials)
    export_to_csv(db, args.collection, args.output)