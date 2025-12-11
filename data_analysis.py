"""
Preliminary Statistics for Compiler Error Message Study

Usage: python preliminary_stats.py study_data.csv
"""

import pandas as pd
import sys


def preliminary_stats(filepath):
    df = pd.read_csv(filepath)
    
    print("=" * 50)
    print("PRELIMINARY RESULTS")
    print("=" * 50)
    
    # Sample size
    print(f"\nResponses collected: {len(df)}")
    print(f"Unique error messages tested: {df['questionId'].nunique()}")
    
    # Likert ratings
    print("\n--- Perceived Comprehensibility (1-5 scale) ---")
    for col, label in [
        ('likert_understanding', 'Understanding'),
        ('likert_helpfulness', 'Helpfulness'),
        ('likert_actionable', 'Actionability')
    ]:
        if col in df.columns:
            median = df[col].median()
            mean = df[col].mean()
            print(f"  {label}: median = {median:.1f}, mean = {mean:.2f}")
    
    # Time
    if 'timeSeconds' in df.columns:
        print(f"\n--- Time to Attempt Fix ---")
        print(f"  Median: {df['timeSeconds'].median():.1f} seconds")
        print(f"  Range: {df['timeSeconds'].min():.0f}–{df['timeSeconds'].max():.0f} seconds")
    
    # Success rate
    success_col = 'codeCorrect' if 'codeCorrect' in df.columns else 'fix_success'
    if success_col in df.columns:
        success_rate = df[success_col].mean() * 100
        print(f"\n--- Fix Success Rate ---")
        print(f"  {success_rate:.1f}% of attempts successfully fixed the error")
    
    # Quick breakdown by language if multiple
    if 'language' in df.columns and df['language'].nunique() > 1:
        print(f"\n--- Responses by Language ---")
        counts = df['language'].value_counts()
        for lang, count in counts.items():
            print(f"  {lang}: {count}")
    
    print("\n" + "=" * 50)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(1)
    preliminary_stats(sys.argv[1])