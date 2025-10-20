question_query = [
    {
        "input": "What tags are currently trending in the https://example.com/category/strategy category?",
        "query": """SELECT tg.description,
                           COUNT(*) AS tag_count
                    FROM app_source s
                    LEFT JOIN app_links l
                        ON s.link_id = l.link_id
                    LEFT JOIN app_tags t
                        ON s.app_id = t.app_id AND t.batch_group = s.batch_group
                    LEFT JOIN tag_desc tg
                        ON t.tag_id = tg.tag_id
                    WHERE l.source_url LIKE CONCAT('https://example.com/category/strategy', '?flavor=trending')
                      AND s.batch_group = 42
                    GROUP BY tg.description
                    ORDER BY tag_count DESC
                    LIMIT 10"""
    },
    {
        "input": "Which publishers have the most apps in the https://example.com/category/horror category?",
        "query": """SELECT pd.publisher_name,
                           COUNT(DISTINCT s.app_id) AS total_apps
                    FROM app_source s
                    LEFT JOIN app_links l
                        ON s.link_id = l.link_id
                    LEFT JOIN app_publishers p
                        ON s.app_id = p.app_id
                    LEFT JOIN publisher_desc pd
                        ON p.publisher_id = pd.publisher_id
                    WHERE l.source_url LIKE CONCAT('https://example.com/category/horror', '?flavor=top')
                      AND s.batch_group = 42
                    GROUP BY pd.publisher_name
                    ORDER BY total_apps DESC
                    LIMIT 10"""
    }
]
