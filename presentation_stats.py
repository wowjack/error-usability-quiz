"""
Presentation Statistics for Compiler Error Message Study

Usage: python presentation_stats.py study_data.csv

Outputs:
    - Console output with all statistics
    - figures/overall_likert.png
    - figures/language_comparison.png
    - figures/language_success_rate.png
    - figures/top_questions.png
"""

import pandas as pd
import matplotlib.pyplot as plt
import sys
from pathlib import Path


def load_data(filepath):
    df = pd.read_csv(filepath)
    for col in ['timeSeconds', 'likert_understanding', 'likert_helpfulness', 
                'likert_actionable', 'languageFamiliarity']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    if 'codeCorrect' in df.columns:
        df['codeCorrect'] = df['codeCorrect'].astype(bool)
    return df


def overall_statistics(df):
    """Calculate overall statistics for the first results slide."""
    print("=" * 55)
    print("OVERALL STATISTICS")
    print("=" * 55)
    
    print(f"\nTotal responses: {len(df)}")
    print(f"Total participants: {df['docId'].nunique() if 'docId' in df.columns else 'N/A'}")
    
    print("\nLikert Ratings (1-5 scale):")
    print(f"  {'Metric':<20} {'Median':>8} {'Mean':>8}")
    print(f"  {'-'*20} {'-'*8} {'-'*8}")
    
    for col, label in [
        ('likert_understanding', 'Understanding'),
        ('likert_helpfulness', 'Helpfulness'),
        ('likert_actionable', 'Actionability')
    ]:
        if col in df.columns:
            print(f"  {label:<20} {df[col].median():>8.1f} {df[col].mean():>8.2f}")
    
    if 'codeCorrect' in df.columns:
        success_rate = df['codeCorrect'].mean() * 100
        print(f"\nFix success rate: {success_rate:.1f}%")
    
    if 'timeSeconds' in df.columns:
        print(f"Median time to fix: {df['timeSeconds'].median():.1f} seconds")


def language_comparison(df):
    """Calculate statistics broken down by language."""
    print("\n" + "=" * 55)
    print("LANGUAGE COMPARISON")
    print("=" * 55)
    
    if 'language' not in df.columns:
        print("No language column found.")
        return None
    
    metrics = {
        'likert_understanding': 'Understanding',
        'likert_helpfulness': 'Helpfulness',
        'likert_actionable': 'Actionability'
    }
    
    # Build comparison table
    rows = []
    for lang in df['language'].unique():
        lang_df = df[df['language'] == lang]
        row = {'Language': lang, 'N': len(lang_df)}
        
        for col, label in metrics.items():
            if col in df.columns:
                row[label] = lang_df[col].mean()
        
        if 'codeCorrect' in df.columns:
            row['Fix Rate'] = lang_df['codeCorrect'].mean() * 100
        
        if 'timeSeconds' in df.columns:
            row['Median Time'] = lang_df['timeSeconds'].median()
        
        rows.append(row)
    
    comparison_df = pd.DataFrame(rows).sort_values('Understanding', ascending=False)
    
    print("\n")
    print(comparison_df.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    
    # Identify best and worst
    best_lang = comparison_df.iloc[0]['Language']
    worst_lang = comparison_df.iloc[-1]['Language']
    print(f"\nBest performing: {best_lang}")
    print(f"Worst performing: {worst_lang}")
    
    return comparison_df


def top_questions_by_language(df, language, n=3):
    """Find the top-rated questions for a specific language."""
    print(f"\n--- Top {n} Questions for {language} ---")
    
    lang_df = df[df['language'] == language].copy()
    
    if lang_df.empty:
        print(f"No data for {language}")
        return None
    
    # Calculate average rating per question
    likert_cols = ['likert_understanding', 'likert_helpfulness', 'likert_actionable']
    available = [c for c in likert_cols if c in df.columns]
    
    lang_df['avg_rating'] = lang_df[available].mean(axis=1)
    
    agg_dict = {
        'avg_rating': 'mean',
        'likert_understanding': 'mean',
        'likert_helpfulness': 'mean',
        'likert_actionable': 'mean',
    }
    if 'codeCorrect' in lang_df.columns:
        agg_dict['codeCorrect'] = 'mean'
    
    by_question = lang_df.groupby('questionId').agg(agg_dict)
    by_question['responses'] = lang_df.groupby('questionId').size()
    
    if 'codeCorrect' in by_question.columns:
        by_question = by_question.rename(columns={'codeCorrect': 'fix_rate'})
    
    by_question = by_question.sort_values('avg_rating', ascending=False)
    
    print(by_question.head(n).round(2).to_string())
    
    return by_question.head(n)


def bottom_questions_by_language(df, language, n=3):
    """Find the lowest-rated questions for a specific language."""
    print(f"\n--- Bottom {n} Questions for {language} ---")
    
    lang_df = df[df['language'] == language].copy()
    
    if lang_df.empty:
        print(f"No data for {language}")
        return None
    
    likert_cols = ['likert_understanding', 'likert_helpfulness', 'likert_actionable']
    available = [c for c in likert_cols if c in df.columns]
    
    lang_df['avg_rating'] = lang_df[available].mean(axis=1)
    
    agg_dict = {
        'avg_rating': 'mean',
        'likert_understanding': 'mean',
        'likert_helpfulness': 'mean',
        'likert_actionable': 'mean',
    }
    if 'codeCorrect' in lang_df.columns:
        agg_dict['codeCorrect'] = 'mean'
    
    by_question = lang_df.groupby('questionId').agg(agg_dict)
    by_question['responses'] = lang_df.groupby('questionId').size()
    
    if 'codeCorrect' in by_question.columns:
        by_question = by_question.rename(columns={'codeCorrect': 'fix_rate'})
    
    by_question = by_question.sort_values('avg_rating', ascending=True)
    
    print(by_question.head(n).round(2).to_string())
    
    return by_question.head(n)


def time_analysis(df):
    """Analyze time to fix in relation to correctness and ratings."""
    print("\n" + "=" * 55)
    print("TIME ANALYSIS")
    print("=" * 55)
    
    if 'timeSeconds' not in df.columns:
        print("No timeSeconds column found.")
        return
    
    print(f"\nOverall time to fix:")
    print(f"  Median: {df['timeSeconds'].median():.1f}s")
    print(f"  Mean: {df['timeSeconds'].mean():.1f}s")
    print(f"  Std: {df['timeSeconds'].std():.1f}s")
    
    # Time by correctness
    if 'codeCorrect' in df.columns:
        print("\n--- Time by Fix Correctness ---")
        correct = df[df['codeCorrect'] == True]['timeSeconds']
        incorrect = df[df['codeCorrect'] == False]['timeSeconds']
        print(f"  Correct fixes:   median = {correct.median():.1f}s, mean = {correct.mean():.1f}s (n={len(correct)})")
        print(f"  Incorrect fixes: median = {incorrect.median():.1f}s, mean = {incorrect.mean():.1f}s (n={len(incorrect)})")
    
    # Time by language
    if 'language' in df.columns:
        print("\n--- Median Time by Language ---")
        time_by_lang = df.groupby('language')['timeSeconds'].median().sort_values()
        for lang, time in time_by_lang.items():
            print(f"  {lang}: {time:.1f}s")


def correctness_analysis(df):
    """Analyze relationship between correctness and Likert ratings."""
    print("\n" + "=" * 55)
    print("CORRECTNESS ANALYSIS")
    print("=" * 55)
    
    if 'codeCorrect' not in df.columns:
        print("No codeCorrect column found.")
        return
    
    print(f"\nOverall fix success rate: {df['codeCorrect'].mean()*100:.1f}%")
    
    # Correctness by helpfulness rating
    print("\n--- Fix Success Rate by Helpfulness Rating ---")
    by_helpful = df.groupby('likert_helpfulness')['codeCorrect'].agg(['mean', 'count'])
    for rating, row in by_helpful.iterrows():
        pct = row['mean'] * 100
        n = int(row['count'])
        bar = '█' * int(pct / 5)
        print(f"  Rating {int(rating)}: {pct:5.1f}% success (n={n:3d}) {bar}")
    
    # Correctness by understanding rating
    print("\n--- Fix Success Rate by Understanding Rating ---")
    by_understand = df.groupby('likert_understanding')['codeCorrect'].agg(['mean', 'count'])
    for rating, row in by_understand.iterrows():
        pct = row['mean'] * 100
        n = int(row['count'])
        bar = '█' * int(pct / 5)
        print(f"  Rating {int(rating)}: {pct:5.1f}% success (n={n:3d}) {bar}")
    
    # Average ratings for correct vs incorrect
    print("\n--- Average Ratings: Correct vs Incorrect Fixes ---")
    for col, label in [('likert_understanding', 'Understanding'), 
                       ('likert_helpfulness', 'Helpfulness'),
                       ('likert_actionable', 'Actionability')]:
        if col in df.columns:
            correct_mean = df[df['codeCorrect'] == True][col].mean()
            incorrect_mean = df[df['codeCorrect'] == False][col].mean()
            print(f"  {label}: correct={correct_mean:.2f}, incorrect={incorrect_mean:.2f}")


def create_figures(df, output_dir='figures'):
    """Generate presentation-ready figures."""
    Path(output_dir).mkdir(exist_ok=True)
    
    colors = ['#4C72B0', '#55A868', '#C44E52']  # Blue, green, red
    
    # Figure 1: Overall Likert distributions
    likert_cols = ['likert_understanding', 'likert_helpfulness', 'likert_actionable']
    labels = ['Understanding', 'Helpfulness', 'Actionability']
    available = [(c, l) for c, l in zip(likert_cols, labels) if c in df.columns]
    
    if available:
        fig, ax = plt.subplots(figsize=(8, 5))
        
        x = [1, 2, 3, 4, 5]
        width = 0.25
        offsets = [-width, 0, width]
        
        for i, (col, label) in enumerate(available):
            counts = df[col].value_counts().sort_index()
            counts = counts.reindex([1, 2, 3, 4, 5], fill_value=0)
            pcts = counts / len(df) * 100
            ax.bar([xi + offsets[i] for xi in x], pcts, width, label=label, color=colors[i])
        
        ax.set_xlabel('Rating', fontsize=12)
        ax.set_ylabel('Percentage of Responses', fontsize=12)
        ax.set_title('Distribution of Likert Ratings', fontsize=14)
        ax.set_xticks(x)
        ax.set_xticklabels(['1\n(Low)', '2', '3', '4', '5\n(High)'])
        ax.legend()
        ax.set_ylim(0, 50)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/overall_likert.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/overall_likert.png")
    
    # Figure 2: Language comparison bar chart
    if 'language' in df.columns:
        languages = df['language'].unique()
        
        fig, ax = plt.subplots(figsize=(10, 5))
        
        x = range(len(languages))
        width = 0.25
        
        for i, (col, label) in enumerate(available):
            means = [df[df['language'] == lang][col].mean() for lang in languages]
            ax.bar([xi + i*width for xi in x], means, width, label=label, color=colors[i])
        
        ax.set_xlabel('Language', fontsize=12)
        ax.set_ylabel('Mean Rating', fontsize=12)
        ax.set_title('Likert Ratings by Language', fontsize=14)
        ax.set_xticks([xi + width for xi in x])
        ax.set_xticklabels(languages)
        ax.legend()
        ax.set_ylim(0, 5)
        ax.axhline(y=3, color='gray', linestyle='--', alpha=0.5, label='Neutral')
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/language_comparison.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/language_comparison.png")
    
    # Figure 3: Fix success rate by language
    if 'language' in df.columns and 'codeCorrect' in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        
        success_rates = df.groupby('language')['codeCorrect'].mean() * 100
        success_rates = success_rates.sort_values(ascending=True)
        
        bars = ax.barh(success_rates.index, success_rates.values, color='#4C72B0')
        ax.set_xlabel('Fix Success Rate (%)', fontsize=12)
        ax.set_title('Fix Success Rate by Language', fontsize=14)
        ax.set_xlim(0, 100)
        
        for bar, val in zip(bars, success_rates.values):
            ax.text(val + 2, bar.get_y() + bar.get_height()/2, f'{val:.1f}%', 
                    va='center', fontsize=11)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/language_success_rate.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/language_success_rate.png")
    
    # Figure 4: Top and bottom questions overall
    likert_cols = ['likert_understanding', 'likert_helpfulness', 'likert_actionable']
    available_cols = [c for c in likert_cols if c in df.columns]
    
    if available_cols and 'questionId' in df.columns:
        df['avg_rating'] = df[available_cols].mean(axis=1)
        by_q = df.groupby('questionId')['avg_rating'].mean().sort_values()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        colors_gradient = ['#C44E52'] * 3 + ['#CCCCCC'] * (len(by_q) - 6) + ['#55A868'] * 3
        if len(by_q) <= 6:
            colors_gradient = ['#C44E52'] * (len(by_q)//2) + ['#55A868'] * (len(by_q) - len(by_q)//2)
        
        bars = ax.barh(range(len(by_q)), by_q.values, color=colors_gradient)
        ax.set_yticks(range(len(by_q)))
        ax.set_yticklabels(by_q.index, fontsize=9)
        ax.set_xlabel('Average Rating', fontsize=12)
        ax.set_title('Questions Ranked by Average Rating', fontsize=14)
        ax.axvline(x=3, color='gray', linestyle='--', alpha=0.5)
        ax.set_xlim(1, 5)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/questions_ranked.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/questions_ranked.png")
    
    # Figure 5: Time distribution by correctness
    if 'timeSeconds' in df.columns and 'codeCorrect' in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        
        correct = df[df['codeCorrect'] == True]['timeSeconds']
        incorrect = df[df['codeCorrect'] == False]['timeSeconds']
        
        ax.hist(correct, bins=20, alpha=0.6, label=f'Correct (n={len(correct)})', color='#55A868')
        ax.hist(incorrect, bins=20, alpha=0.6, label=f'Incorrect (n={len(incorrect)})', color='#C44E52')
        
        ax.axvline(correct.median(), color='#55A868', linestyle='--', linewidth=2)
        ax.axvline(incorrect.median(), color='#C44E52', linestyle='--', linewidth=2)
        
        ax.set_xlabel('Time (seconds)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.set_title('Time to Fix by Correctness', fontsize=14)
        ax.legend()
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/time_by_correctness.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/time_by_correctness.png")
    
    # Figure 6: Success rate by helpfulness rating
    if 'likert_helpfulness' in df.columns and 'codeCorrect' in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        
        by_helpful = df.groupby('likert_helpfulness')['codeCorrect'].mean() * 100
        
        bars = ax.bar(by_helpful.index, by_helpful.values, color='#4C72B0')
        ax.set_xlabel('Actionability Rating', fontsize=12)
        ax.set_ylabel('Fix Success Rate (%)', fontsize=12)
        ax.set_title('Fix Success Rate by Perceived Actionability', fontsize=14)
        ax.set_xticks([1, 2, 3, 4, 5])
        ax.set_ylim(0, 100)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 2,
                    f'{height:.0f}%', ha='center', va='bottom', fontsize=10)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/success_by_actionability.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/success_by_actionability.png")
    
    # Figure 7: Median time by language
    if 'timeSeconds' in df.columns and 'language' in df.columns:
        fig, ax = plt.subplots(figsize=(8, 5))
        
        time_by_lang = df.groupby('language')['timeSeconds'].median().sort_values(ascending=True)
        
        bars = ax.barh(time_by_lang.index, time_by_lang.values, color='#4C72B0')
        ax.set_xlabel('Median Time (seconds)', fontsize=12)
        ax.set_title('Median Time to Fix by Language', fontsize=14)
        
        for bar, val in zip(bars, time_by_lang.values):
            ax.text(val + 1, bar.get_y() + bar.get_height()/2, f'{val:.1f}s', 
                    va='center', fontsize=11)
        
        plt.tight_layout()
        plt.savefig(f'{output_dir}/time_by_language.png', dpi=150, bbox_inches='tight')
        plt.close()
        print(f"Saved: {output_dir}/time_by_language.png")
    
    print(f"\nAll figures saved to {output_dir}/")
    
    print(f"\nAll figures saved to {output_dir}/")


def main(filepath):
    df = load_data(filepath)
    print(f"Loaded {len(df)} records from {filepath}\n")
    
    # Overall stats
    overall_statistics(df)
    
    # Language comparison
    comparison = language_comparison(df)
    
    # Time analysis
    time_analysis(df)
    
    # Correctness analysis
    correctness_analysis(df)
    
    # Top/bottom questions for best and worst languages
    if comparison is not None and len(comparison) > 0:
        best_lang = comparison.iloc[0]['Language']
        worst_lang = comparison.iloc[-1]['Language']
        
        print("\n" + "=" * 55)
        print("QUESTION-LEVEL ANALYSIS")
        print("=" * 55)
        
        top_questions_by_language(df, best_lang)
        bottom_questions_by_language(df, worst_lang)
    
    # Generate figures
    print("\n" + "=" * 55)
    print("GENERATING FIGURES")
    print("=" * 55)
    create_figures(df)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python presentation_stats.py <data.csv>")
        sys.exit(1)
    main(sys.argv[1])