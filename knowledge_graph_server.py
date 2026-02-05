"""
营销知识图谱 MCP 服务器 - Demo版本
专注于 Tool 2: search_inference_chains

严格按照智小虎修订设计文档 v1.0 的 Tool 2 规格实现
"""

import asyncio
from typing import List, Dict, Any, Optional, Literal
from fastmcp import FastMCP, Context
from pydantic import BaseModel, Field

# ==================== MCP 服务器 ====================

mcp = FastMCP("Knowledge Graph Server")


# ==================== 必选 Tool 2: search_inference_chains ====================

@mcp.tool
async def search_inference_chains(
    ctx: Context,
    query_text: str = Field(..., description="自然语言检索描述"),
    task_type: Optional[Literal["positioning", "communication", "growth", "campaign"]] = Field(None, description="任务类型"),
    context_filters: Optional[Dict[str, Any]] = Field(None, description="结构化情境条件（brand_position/budget_level/...）"),
    constraint_tags: Optional[Dict[str, Any]] = Field(None, description="可落地约束（channel_mix/capability_tags/compliance_risk/price_band/time_window/audience_* 等）"),
    success_metric_type: Optional[str] = Field(None, description="成功指标类型"),
    preferred_mechanisms: Optional[List[str]] = Field(None, description="机制偏好（可选）"),
    excluded_mechanisms: Optional[List[str]] = Field(None, description="机制排除（可选）"),
    top_k: int = Field(default=5, description="返回结果数量"),
    candidate_pool: int = Field(default=150, description="候选池大小"),
    min_evidence_strength: float = Field(default=0.3, description="最小证据强度"),
    expand_evidence: bool = Field(default=True, description="是否展开证据"),
    expand_related_mechanisms: bool = Field(default=True, description="是否展开相关机制"),
    expand_sub_chains: bool = Field(default=False, description="是否展开子链")
) -> Dict[str, Any]:
    """
    基于任务类型 + 情境条件 + 可落地约束检索推理链，返回可迁移且可执行的机制与路径，并给出 why/why-not 与边界校验。
    
    典型调用时机：
    - 每个模块生成前（尤其 Background/Strategy/Planner）
    - Ask AI 修订时用于补充参考与对比
    
    硬性返回要求（v1.0）：
    - 每条结果必须包含：match_explanation（why）、mismatch_explanation（why-not）、boundary_check（✅/⚠️/❌ + 需补充信息）
    - 必须拆解并返回：semantic_score/context_match_score/feasibility_score/evidence_score/final_score
    """
    
    await ctx.info(f"正在搜索推理链: {query_text}")
    await ctx.info(f"查询参数: task_type={task_type}, top_k={top_k}, candidate_pool={candidate_pool}")
    
    # TODO: 实际实现步骤：
    # ============================================================
    # 1. 向量检索：使用 query_text 在向量数据库中检索 candidate_pool 条候选
    #    embeddings = await embed_query(query_text)
    #    candidates = await vector_search(embeddings, top_k=candidate_pool)
    # 
    # 2. 情境过滤：根据 context_filters 和 constraint_tags 过滤候选
    #    filtered = filter_by_context(candidates, context_filters, constraint_tags)
    # 
    # 3. 机制过滤：根据 preferred_mechanisms 和 excluded_mechanisms 过滤
    #    filtered = filter_by_mechanisms(filtered, preferred_mechanisms, excluded_mechanisms)
    # 
    # 4. 证据过滤：过滤证据强度低于 min_evidence_strength 的结果
    #    filtered = [c for c in filtered if c['evidence_strength'] >= min_evidence_strength]
    # 
    # 5. 分数计算：为每条结果计算各项分数
    #    for chain in filtered:
    #        chain['semantic_score'] = calculate_semantic_score(query_text, chain)
    #        chain['context_match_score'] = calculate_context_match(chain, context_filters, constraint_tags)
    #        chain['feasibility_score'] = calculate_feasibility(chain, constraint_tags)
    #        chain['evidence_score'] = chain['evidence_strength']
    #        chain['final_score'] = weighted_average(
    #            semantic=chain['semantic_score'],
    #            context=chain['context_match_score'],
    #            feasibility=chain['feasibility_score'],
    #            evidence=chain['evidence_score']
    #        )
    # 
    # 6. 排序与限制：按 final_score 降序排序，返回 top_k 条
    #    ranked = sorted(filtered, key=lambda x: x['final_score'], reverse=True)
    #    top_chains = ranked[:top_k]
    # 
    # 7. 生成解释：为每条结果生成 match_explanation, mismatch_explanation, boundary_check
    #    for chain in top_chains:
    #        chain['match_explanation'] = generate_match_explanation(chain, query_text, context_filters, constraint_tags)
    #        chain['mismatch_explanation'] = generate_mismatch_explanation(chain, constraint_tags)
    #        chain['boundary_check'] = generate_boundary_check(chain, constraint_tags)
    # 
    # 8. 可选展开：根据参数展开 evidence, related_mechanisms, sub_chains
    # ============================================================
    
    # 模拟返回数据（严格符合设计文档的返回要求）
    mock_chains = [
        {
            "chain_code": "IC_2024_0001",
            "title": "社交媒体病毒式传播策略",
            "description": "通过制造话题性和互动性内容，利用社交媒体的传播特性实现快速扩散",
            "context": {
                "task_type": "communication",
                "required_capabilities": ["content_team", "performance_ads"],
                "recommended_duration_weeks": 4,
                "success_metric_type": "awareness"
            },
            "mechanisms": [
                "social_sharing_incentive",
                "viral_content_loop",
                "koc_seeding"
            ],
            "pathway": {
                "actions": [
                    "制造话题性内容",
                    "设计低门槛互动活动",
                    "投放KOC启动种子传播",
                    "设置分享激励机制"
                ],
                "boundary": "热点周期约3-5天，需要快速响应和持续内容供应",
                "rationale": "社交媒体的裂变传播特性可以实现指数级增长"
            },
            "boundary_conditions": [
                "适合C端消费品",
                "需要有话题制造能力",
                "需要快速响应机制"
            ],
            "contraindications": [
                "不适合需要建立长期品牌信任的场景",
                "不适合B2B业务",
                "不适合敏感话题行业"
            ],
            # === 硬性要求字段：match_explanation ===
            "match_explanation": {
                "why_match": "品牌是challenger定位，需要快速提升知名度；预算中等，符合社交媒体传播成本；渠道mix中xhs_strong、douyin_medium，适合病毒传播",
                "semantic_match": "query_text中的'提升品牌认知度'与推理链'病毒式传播策略'语义高度相关",
                "context_alignment": "budget_level=medium, brand_position=challenger 完全匹配",
                "mechanism_relevance": "preferred_mechanisms中包含社交传播相关机制"
            },
            # === 硬性要求字段：mismatch_explanation ===
            "mismatch_explanation": {
                "risks": [
                    "难以控制传播方向，可能引发负面舆情",
                    "热点持续时间短，需要持续投入",
                    "对内容创意要求极高"
                ],
                "capability_gaps": [
                    "如果content_team能力不足，难以持续产出话题性内容"
                ],
                "alternatives": "可以考虑KOL深度种草策略，风险更低但见效较慢"
            },
            # === 硬性要求字段：boundary_check ===
            "boundary_check": {
                "status": "⚠️",  # ✅/⚠️/❌
                "checks": [
                    {
                        "dimension": "预算可行性",
                        "status": "✅",
                        "detail": "预算中等，足以支撑KOC投放和活动奖励"
                    },
                    {
                        "dimension": "渠道匹配度",
                        "status": "✅",
                        "detail": "小红书、抖音是病毒传播的核心渠道"
                    },
                    {
                        "dimension": "合规风险",
                        "status": "⚠️",
                        "detail": "需要避免低俗内容和敏感话题，注意广告法合规",
                        "need_more_info": "请确认品牌所属行业是否有特殊合规要求"
                    }
                ],
                "overall_assessment": "整体可行，但需要注意内容合规性和传播方向控制",
                "required_supplements": [
                    "明确的合规要求",
                    "应急预案（应对负面舆情）"
                ]
            },
            # === 硬性要求字段：分数拆解 ===
            "scores": {
                "semantic_score": 0.90,
                "context_match_score": 0.85,
                "feasibility_score": 0.75,
                "evidence_score": 0.80,
                "final_score": 0.82
            },
            # === 证据 ===
            "evidence_strength": 0.80,
            "evidence_level": "strong",
            "evidence_count": 12,
            "evidence_cases": [
                {
                    "case_name": "瑞幸咖啡酱香拿铁",
                    "outcome_metrics": {
                        "sales": "3天销售额破亿",
                        "social_buzz": "微博话题阅读量10亿+",
                        "roi": "ROI约为1:3"
                    },
                    "key_tactics": "联名茅台制造话题，利用社交平台裂变传播",
                    "applicability": "同样采用话题制造+社交裂变的机制"
                }
            ] if expand_evidence else [],
            "related_mechanisms": [
                {
                    "code": "community_seeding",
                    "name": "社群种草",
                    "relationship": "complementary"
                }
            ] if expand_related_mechanisms else []
        },
        {
            "chain_code": "IC_2024_0002",
            "title": "KOL深度种草策略",
            "description": "通过行业意见领袖的深度内容种草，建立用户信任，驱动购买决策",
            "context": {
                "task_type": "communication",
                "required_capabilities": ["content_team", "pr"],
                "recommended_duration_weeks": 8,
                "success_metric_type": "conversion"
            },
            "mechanisms": [
                "social_proof",
                "authority_influence",
                "word_of_mouth_amplification"
            ],
            "pathway": {
                "actions": [
                    "筛选与品牌调性匹配的KOL",
                    "制作深度测评和使用体验内容",
                    "强调真实性和个人感受",
                    "多层级KOL组合投放"
                ],
                "boundary": "KOL合作周期较长，需要预留充足时间",
                "rationale": "消费者对意见领袖的信任度高于品牌广告"
            },
            "boundary_conditions": [
                "适合美妆、服饰、数码等体验型产品",
                "需要有KOL合作预算",
                "产品需要具备可种草的卖点"
            ],
            "contraindications": [
                "不适合预算有限的品牌",
                "不适合B2B产品",
                "不适合产品价格极低的快速消费品"
            ],
            "match_explanation": {
                "why_match": "品牌目标是提升consideration和conversion，KOL种草能有效建立信任；capability_tags中有pr能力，适合KOL合作",
                "semantic_match": "query_text中'提升品牌认知度'的延伸需求",
                "context_alignment": "price_band=mid, audience_type=niche 适合KOL精准触达",
                "mechanism_relevance": "social_proof机制与转化目标高度匹配"
            },
            "mismatch_explanation": {
                "risks": [
                    "KOL合作成本较高",
                    "效果难以量化追踪",
                    "KOL本身可能发生负面事件"
                ],
                "capability_gaps": [
                    "如果没有KOL资源整合能力，执行难度较大"
                ],
                "alternatives": "可以考虑KOC投放，成本更低但影响力较弱"
            },
            "boundary_check": {
                "status": "✅",
                "checks": [
                    {
                        "dimension": "预算可行性",
                        "status": "⚠️",
                        "detail": "中等预算可能只能覆盖少量KOL，建议搭配KOC策略"
                    },
                    {
                        "dimension": "渠道匹配度",
                        "status": "✅",
                        "detail": "小红书是KOL种草的核心渠道"
                    },
                    {
                        "dimension": "合规风险",
                        "status": "✅",
                        "detail": "风险较低，注意广告法合规即可"
                    }
                ],
                "overall_assessment": "适合建立品牌信任和提升转化，建议结合病毒传播策略实现短期+长期效果",
                "required_supplements": [
                    "明确的KOL预算分配",
                    "KOL筛选标准"
                ]
            },
            "scores": {
                "semantic_score": 0.82,
                "context_match_score": 0.88,
                "feasibility_score": 0.70,
                "evidence_score": 0.85,
                "final_score": 0.81
            },
            "evidence_strength": 0.85,
            "evidence_level": "strong",
            "evidence_count": 8,
            "evidence_cases": [] if not expand_evidence else [],
            "related_mechanisms": [] if not expand_related_mechanisms else []
        }
    ]
    
    # 过滤返回 top_k
    result_chains = mock_chains[:top_k]
    
    result = {
        "chains": result_chains,
        "total_count": len(mock_chains),
        "search_summary": f"基于query_text='{query_text}'，从candidate_pool={candidate_pool}条候选中检索到{len(mock_chains)}条相关推理链",
        "search_params": {
            "task_type": task_type,
            "context_filters": context_filters,
            "constraint_tags": constraint_tags,
            "min_evidence_strength": min_evidence_strength,
            "preferred_mechanisms": preferred_mechanisms,
            "excluded_mechanisms": excluded_mechanisms
        }
    }
    
    await ctx.info(f"搜索完成，返回 {len(result['chains'])} 条推理链")
    await ctx.info(f"最高分数: {max([c['scores']['final_score'] for c in result_chains]) if result_chains else 0}")
    
    return result


# ==================== 资源定义 ====================

@mcp.resource("kg://info")
def get_knowledge_graph_info():
    """返回知识图谱服务器的基本信息"""
    return {
        "name": "营销知识图谱服务器",
        "version": "0.1.0-demo",
        "description": "基于营销案例和推理链的知识图谱系统",
        "available_tools": [
            "search_inference_chains"
        ],
        "status": "Demo版本，search_inference_chains返回模拟数据"
    }


# ==================== 启动入口 ====================

if __name__ == "__main__":
    mcp.run(transport="stdio")
