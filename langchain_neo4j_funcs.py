"""مولّد تلقائياً — مكتبة langchain_neo4j لـ APL.

مكتبة langchain_neo4j للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_neo4j، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_NEO4J_FUNCS = {
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_نيو_4_ج_تشات_ميساج_هيستوري": "langchain_neo4j.chat_message_histories.neo4j.Neo4jChatMessageHistory",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_نيو_4_ج_تشات_ميساج_هيستوري_أضف_ميساج": "langchain_neo4j.chat_message_histories.neo4j.Neo4jChatMessageHistory.add_message",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_نيو_4_ج_تشات_ميساج_هيستوري_امسح": "langchain_neo4j.chat_message_histories.neo4j.Neo4jChatMessageHistory.clear",
    "مكتبة_تشيكبوينت_أساس_أساس_نيو_4_ج_سافير": "langchain_neo4j.checkpoint.base.BaseNeo4jSaver",
    "مكتبة_تشيكبوينت_أساس_أساس_نيو_4_ج_سافير_جلب_التالي_فيرسيون": "langchain_neo4j.checkpoint.base.BaseNeo4jSaver.get_next_version",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير": "langchain_neo4j.checkpoint.Neo4jSaver",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_أغلق": "langchain_neo4j.checkpoint.Neo4jSaver.close",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_احذف_ثريد": "langchain_neo4j.checkpoint.Neo4jSaver.delete_thread",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_بوت": "langchain_neo4j.checkpoint.Neo4jSaver.put",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_بوت_وريتيس": "langchain_neo4j.checkpoint.Neo4jSaver.put_writes",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_جلب_صف": "langchain_neo4j.checkpoint.Neo4jSaver.get_tuple",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_سيتوب": "langchain_neo4j.checkpoint.Neo4jSaver.setup",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_فروم_كون_نص": "langchain_neo4j.checkpoint.Neo4jSaver.from_conn_string",
    "مكتبة_تشيكبوينت_نيو_4_ج_سافير_قائمة": "langchain_neo4j.checkpoint.Neo4jSaver.list",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_أغلق": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.close",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_ابوت": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.aput",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_ابوت_وريتيس": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.aput_writes",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_اجيت_صف": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.aget_tuple",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_احذف_ثريد": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.delete_thread",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_اديليت_ثريد": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.adelete_thread",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_اليست": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.alist",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_بوت": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.put",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_بوت_وريتيس": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.put_writes",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_جلب_صف": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.get_tuple",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_سيتوب": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.setup",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_فروم_كون_نص": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.from_conn_string",
    "مكتبة_تشيكبوينت_يو_اسينك_نيو_4_ج_سافير_قائمة": "langchain_neo4j.checkpoint.aio.AsyncNeo4jSaver.list",
    "مكتبة_تشينس_جراف_قا_سيفير_جراف_سيفير_QA_سلسلة": "langchain_neo4j.chains.graph_qa.cypher.GraphCypherQAChain",
    "مكتبة_تشينس_جراف_قا_سيفير_جراف_سيفير_QA_سلسلة_فروم_لم": "langchain_neo4j.chains.graph_qa.cypher.GraphCypherQAChain.from_llm",
    "مكتبة_تشينس_جراف_قا_سيفير_جلب_فونكتيون_ريسبونس": "langchain_neo4j.chains.graph_qa.cypher.get_function_response",
    "مكتبة_تشينس_جراف_قا_سيفير_كونستروكت_ستشيما": "langchain_neo4j.chains.graph_qa.cypher.construct_schema",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_ستشيما": "langchain_neo4j.chains.graph_qa.cypher_utils.Schema",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_جودج_ديريكتيون": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.judge_direction",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_ديتيكت_ريلاتيون_أنواع": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.detect_relation_types",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_ديتيكت_لابيلس": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.detect_labels",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_ديتيكت_نود_فاريابليس": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.detect_node_variables",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_فيريفي_ستشيما": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.verify_schema",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_كلين_نود": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.clean_node",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_كوريكت_كويري": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.correct_query",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_يكستراكت_باثس": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.extract_paths",
    "مكتبة_تشينس_جراف_قا_سيفير_وتيلس_سيفير_كويري_كوريكتور_يكستراكت_نود_فاريابل": "langchain_neo4j.chains.graph_qa.cypher_utils.CypherQueryCorrector.extract_node_variable",
    "مكتبة_جراف_ترانسفورميرس_لم_LLM_جراف_ترانسفورمير": "langchain_neo4j.graph_transformers.llm.LLMGraphTransformer",
    "مكتبة_جراف_ترانسفورميرس_لم_LLM_جراف_ترانسفورمير_ابروسيس_ريسبونس": "langchain_neo4j.graph_transformers.llm.LLMGraphTransformer.aprocess_response",
    "مكتبة_جراف_ترانسفورميرس_لم_LLM_جراف_ترانسفورمير_اكونفيرت_إلى_جراف_دوكومينتس": "langchain_neo4j.graph_transformers.llm.LLMGraphTransformer.aconvert_to_graph_documents",
    "مكتبة_جراف_ترانسفورميرس_لم_LLM_جراف_ترانسفورمير_بروسيس_ريسبونس": "langchain_neo4j.graph_transformers.llm.LLMGraphTransformer.process_response",
    "مكتبة_جراف_ترانسفورميرس_لم_LLM_جراف_ترانسفورمير_كونفيرت_إلى_جراف_دوكومينتس": "langchain_neo4j.graph_transformers.llm.LLMGraphTransformer.convert_to_graph_documents",
    "مكتبة_جراف_ترانسفورميرس_لم_إنشاء_سيمبل_موديل": "langchain_neo4j.graph_transformers.llm.create_simple_model",
    "مكتبة_جراف_ترانسفورميرس_لم_إنشاء_ونستروكتوريد_برومبت": "langchain_neo4j.graph_transformers.llm.create_unstructured_prompt",
    "مكتبة_جراف_ترانسفورميرس_لم_جلب_افتراضي_برومبت": "langchain_neo4j.graph_transformers.llm.get_default_prompt",
    "مكتبة_جراف_ترانسفورميرس_لم_طبّق_إلى_أساس_ريلاتيونشيب": "langchain_neo4j.graph_transformers.llm.map_to_base_relationship",
    "مكتبة_جراف_ترانسفورميرس_لم_طبّق_إلى_أساس_نود": "langchain_neo4j.graph_transformers.llm.map_to_base_node",
    "مكتبة_جراف_ترانسفورميرس_لم_فاليدات_اند_جلب_ريلاتيونشيب_نوع": "langchain_neo4j.graph_transformers.llm.validate_and_get_relationship_type",
    "مكتبة_جراف_ترانسفورميرس_لم_فورمات_بروبيرتي_مفتاح": "langchain_neo4j.graph_transformers.llm.format_property_key",
    "مكتبة_جراف_ترانسفورميرس_لم_وبتيونال_ينوم_فيلد": "langchain_neo4j.graph_transformers.llm.optional_enum_field",
    "مكتبة_جراف_ترانسفورميرس_لم_ونستروكتوريد_ريلاتيون": "langchain_neo4j.graph_transformers.llm.UnstructuredRelation",
    "مكتبة_جرافس_جراف_دوكومينت_جراف_دوكومينت": "langchain_neo4j.graphs.graph_document.GraphDocument",
    "مكتبة_جرافس_جراف_دوكومينت_ريلاتيونشيب": "langchain_neo4j.graphs.graph_document.Relationship",
    "مكتبة_جرافس_جراف_دوكومينت_نود": "langchain_neo4j.graphs.graph_document.Node",
    "مكتبة_جرافس_جراف_ستور_جراف_ستور": "langchain_neo4j.graphs.graph_store.GraphStore",
    "مكتبة_جرافس_جراف_ستور_جراف_ستور_أضف_جراف_دوكومينتس": "langchain_neo4j.graphs.graph_store.GraphStore.add_graph_documents",
    "مكتبة_جرافس_جراف_ستور_جراف_ستور_ريفريش_ستشيما": "langchain_neo4j.graphs.graph_store.GraphStore.refresh_schema",
    "مكتبة_جرافس_جراف_ستور_جراف_ستور_كويري": "langchain_neo4j.graphs.graph_store.GraphStore.query",
    "مكتبة_جرافس_نيو_4_ج_جراف_نيو_4_ج_جراف": "langchain_neo4j.graphs.neo4j_graph.Neo4jGraph",
    "مكتبة_جرافس_نيو_4_ج_جراف_نيو_4_ج_جراف_أضف_جراف_دوكومينتس": "langchain_neo4j.graphs.neo4j_graph.Neo4jGraph.add_graph_documents",
    "مكتبة_جرافس_نيو_4_ج_جراف_نيو_4_ج_جراف_أغلق": "langchain_neo4j.graphs.neo4j_graph.Neo4jGraph.close",
    "مكتبة_جرافس_نيو_4_ج_جراف_نيو_4_ج_جراف_ريفريش_ستشيما": "langchain_neo4j.graphs.neo4j_graph.Neo4jGraph.refresh_schema",
    "مكتبة_جرافس_نيو_4_ج_جراف_نيو_4_ج_جراف_كويري": "langchain_neo4j.graphs.neo4j_graph.Neo4jGraph.query",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_احذف_لوسين_تشارس": "langchain_neo4j.vectorstores.neo4j_vector.remove_lucene_chars",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_بيانات_ينجيستيون_نوت_سوبورتيد": "langchain_neo4j.vectorstores.neo4j_vector.DataIngestionNotSupported",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_تشيك_يف_نوت_نول": "langchain_neo4j.vectorstores.neo4j_vector.check_if_not_null",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_قاموس_إلى_يامل_نص": "langchain_neo4j.vectorstores.neo4j_vector.dict_to_yaml_str",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_أضف_تيكستس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.add_texts",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_أضف_يمبيدينجس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.add_embeddings",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.max_marginal_relevance_search",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_إنشاء_جديد_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.create_new_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_إنشاء_جديد_كيورد_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.create_new_keyword_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_ريتريف_يكسيستينج_فتس_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.retrieve_existing_fts_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_ريتريف_يكسيستينج_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.retrieve_existing_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_سيميلاريتي_سيرتش": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.similarity_search",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.similarity_search_by_vector",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.similarity_search_with_score",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_سيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.similarity_search_with_score_by_vector",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_تيكستس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_texts",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_دوكومينتس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_documents",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_يكسيستينج_جراف": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_existing_graph",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_يكسيستينج_ريلاتيونشيب_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_existing_relationship_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_يكسيستينج_فهرس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_existing_index",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فروم_يمبيدينجس": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.from_embeddings",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_فيريفي_فيرسيون": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.verify_version",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_نيو_4_ج_فيكتور_كويري": "langchain_neo4j.vectorstores.neo4j_vector.Neo4jVector.query",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي": "langchain_neo4j.vectorstores.utils.DistanceStrategy",
    "مكتبة_كويري_كونستروكتورس_نيو_4_ج_نيو_4_ج_ترانسلاتور": "langchain_neo4j.query_constructors.neo4j.Neo4jTranslator",
    "مكتبة_كويري_كونستروكتورس_نيو_4_ج_نيو_4_ج_ترانسلاتور_فيسيت_ستروكتوريد_كويري": "langchain_neo4j.query_constructors.neo4j.Neo4jTranslator.visit_structured_query",
    "مكتبة_كويري_كونستروكتورس_نيو_4_ج_نيو_4_ج_ترانسلاتور_فيسيت_كومباريسون": "langchain_neo4j.query_constructors.neo4j.Neo4jTranslator.visit_comparison",
    "مكتبة_كويري_كونستروكتورس_نيو_4_ج_نيو_4_ج_ترانسلاتور_فيسيت_وبيراتيون": "langchain_neo4j.query_constructors.neo4j.Neo4jTranslator.visit_operation",
}

LANGCHAIN_NEO4J_CONSTS = {
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_ADD_ميساج_QUERY": "langchain_neo4j.chat_message_histories.neo4j.ADD_MESSAGE_QUERY",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_GET_ميساجيس_QUERY": "langchain_neo4j.chat_message_histories.neo4j.GET_MESSAGES_QUERY",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_إنشاء_سيسيون_NODE_QUERY": "langchain_neo4j.chat_message_histories.neo4j.CREATE_SESSION_NODE_QUERY",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_احذف_سيسيون_AND_ميساجيس_QUERY": "langchain_neo4j.chat_message_histories.neo4j.DELETE_SESSION_AND_MESSAGES_QUERY",
    "مكتبة_تشات_ميساج_هيستوريس_نيو_4_ج_احذف_ميساجيس_QUERY": "langchain_neo4j.chat_message_histories.neo4j.DELETE_MESSAGES_QUERY",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_اكتيف_برانتش": "langchain_neo4j.checkpoint.base.CYPHER_GET_ACTIVE_BRANCH",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_اكتيف_برانتش_HEAD": "langchain_neo4j.checkpoint.base.CYPHER_GET_ACTIVE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.base.CYPHER_GET_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_تشيكبوينت_BY_ID": "langchain_neo4j.checkpoint.base.CYPHER_GET_CHECKPOINT_BY_ID",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_تشيكبوينت_TREE": "langchain_neo4j.checkpoint.base.CYPHER_GET_CHECKPOINT_TREE",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_لاتيست_تشيكبوينت": "langchain_neo4j.checkpoint.base.CYPHER_GET_LATEST_CHECKPOINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_GET_وريتيس": "langchain_neo4j.checkpoint.base.CYPHER_GET_WRITES",
    "مكتبة_تشيكبوينت_أساس_سيفير_LINK_بارينت_تشيكبوينت": "langchain_neo4j.checkpoint.base.CYPHER_LINK_PARENT_CHECKPOINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_LIST_برانتش_تشيكبوينتس": "langchain_neo4j.checkpoint.base.CYPHER_LIST_BRANCH_CHECKPOINTS",
    "مكتبة_تشيكبوينت_أساس_سيفير_LIST_برانتشيس": "langchain_neo4j.checkpoint.base.CYPHER_LIST_BRANCHES",
    "مكتبة_تشيكبوينت_أساس_سيفير_LIST_تشيكبوينتس": "langchain_neo4j.checkpoint.base.CYPHER_LIST_CHECKPOINTS",
    "مكتبة_تشيكبوينت_أساس_سيفير_SET_اكتيف_برانتش": "langchain_neo4j.checkpoint.base.CYPHER_SET_ACTIVE_BRANCH",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_MAIN_برانتش": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_MAIN_BRANCH",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_برانتش": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_BRANCH",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_برانتش_NAME_INDEX": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_BRANCH_NAME_INDEX",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_برانتش_كونسترينت": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_BRANCH_CONSTRAINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_تشانيل_STATE_كونسترينت": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_CHANNEL_STATE_CONSTRAINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_تشيكبوينت_ID_INDEX": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_CHECKPOINT_ID_INDEX",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_تشيكبوينت_كريتيد_INDEX": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_CHECKPOINT_CREATED_INDEX",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_تشيكبوينت_كونسترينت": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_CHECKPOINT_CONSTRAINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_إنشاء_ثريد_كونسترينت": "langchain_neo4j.checkpoint.base.CYPHER_CREATE_THREAD_CONSTRAINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_احذف_برانتش": "langchain_neo4j.checkpoint.base.CYPHER_DELETE_BRANCH",
    "مكتبة_تشيكبوينت_أساس_سيفير_احذف_ثريد": "langchain_neo4j.checkpoint.base.CYPHER_DELETE_THREAD",
    "مكتبة_تشيكبوينت_أساس_سيفير_احذف_ورفان_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.base.CYPHER_DELETE_ORPHAN_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_أساس_سيفير_ثريد_HAS_برانتشيس": "langchain_neo4j.checkpoint.base.CYPHER_THREAD_HAS_BRANCHES",
    "مكتبة_تشيكبوينت_أساس_سيفير_حدّث_برانتش_HEAD": "langchain_neo4j.checkpoint.base.CYPHER_UPDATE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_أساس_سيفير_وبسيرت_WRITE": "langchain_neo4j.checkpoint.base.CYPHER_UPSERT_WRITE",
    "مكتبة_تشيكبوينت_أساس_سيفير_وبسيرت_تشانيل_STATE": "langchain_neo4j.checkpoint.base.CYPHER_UPSERT_CHANNEL_STATE",
    "مكتبة_تشيكبوينت_أساس_سيفير_وبسيرت_تشيكبوينت": "langchain_neo4j.checkpoint.base.CYPHER_UPSERT_CHECKPOINT",
    "مكتبة_تشيكبوينت_أساس_سيفير_وبسيرت_تشيكبوينت_سيمبل": "langchain_neo4j.checkpoint.base.CYPHER_UPSERT_CHECKPOINT_SIMPLE",
    "مكتبة_تشيكبوينت_سيفير_GET_اكتيف_برانتش_HEAD": "langchain_neo4j.checkpoint.CYPHER_GET_ACTIVE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_سيفير_GET_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.CYPHER_GET_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_سيفير_GET_تشيكبوينت_BY_ID": "langchain_neo4j.checkpoint.CYPHER_GET_CHECKPOINT_BY_ID",
    "مكتبة_تشيكبوينت_سيفير_GET_لاتيست_تشيكبوينت": "langchain_neo4j.checkpoint.CYPHER_GET_LATEST_CHECKPOINT",
    "مكتبة_تشيكبوينت_سيفير_GET_وريتيس": "langchain_neo4j.checkpoint.CYPHER_GET_WRITES",
    "مكتبة_تشيكبوينت_سيفير_LINK_بارينت_تشيكبوينت": "langchain_neo4j.checkpoint.CYPHER_LINK_PARENT_CHECKPOINT",
    "مكتبة_تشيكبوينت_سيفير_LIST_تشيكبوينتس": "langchain_neo4j.checkpoint.CYPHER_LIST_CHECKPOINTS",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_MAIN_برانتش": "langchain_neo4j.checkpoint.CYPHER_CREATE_MAIN_BRANCH",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_برانتش_NAME_INDEX": "langchain_neo4j.checkpoint.CYPHER_CREATE_BRANCH_NAME_INDEX",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_برانتش_كونسترينت": "langchain_neo4j.checkpoint.CYPHER_CREATE_BRANCH_CONSTRAINT",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_تشانيل_STATE_كونسترينت": "langchain_neo4j.checkpoint.CYPHER_CREATE_CHANNEL_STATE_CONSTRAINT",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_تشيكبوينت_ID_INDEX": "langchain_neo4j.checkpoint.CYPHER_CREATE_CHECKPOINT_ID_INDEX",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_تشيكبوينت_كريتيد_INDEX": "langchain_neo4j.checkpoint.CYPHER_CREATE_CHECKPOINT_CREATED_INDEX",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_تشيكبوينت_كونسترينت": "langchain_neo4j.checkpoint.CYPHER_CREATE_CHECKPOINT_CONSTRAINT",
    "مكتبة_تشيكبوينت_سيفير_إنشاء_ثريد_كونسترينت": "langchain_neo4j.checkpoint.CYPHER_CREATE_THREAD_CONSTRAINT",
    "مكتبة_تشيكبوينت_سيفير_احذف_ثريد": "langchain_neo4j.checkpoint.CYPHER_DELETE_THREAD",
    "مكتبة_تشيكبوينت_سيفير_احذف_ورفان_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.CYPHER_DELETE_ORPHAN_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_سيفير_ثريد_HAS_برانتشيس": "langchain_neo4j.checkpoint.CYPHER_THREAD_HAS_BRANCHES",
    "مكتبة_تشيكبوينت_سيفير_حدّث_برانتش_HEAD": "langchain_neo4j.checkpoint.CYPHER_UPDATE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_سيفير_وبسيرت_WRITE": "langchain_neo4j.checkpoint.CYPHER_UPSERT_WRITE",
    "مكتبة_تشيكبوينت_سيفير_وبسيرت_تشانيل_STATE": "langchain_neo4j.checkpoint.CYPHER_UPSERT_CHANNEL_STATE",
    "مكتبة_تشيكبوينت_سيفير_وبسيرت_تشيكبوينت_سيمبل": "langchain_neo4j.checkpoint.CYPHER_UPSERT_CHECKPOINT_SIMPLE",
    "مكتبة_تشيكبوينت_يو_سيفير_GET_اكتيف_برانتش_HEAD": "langchain_neo4j.checkpoint.aio.CYPHER_GET_ACTIVE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_يو_سيفير_GET_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.aio.CYPHER_GET_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_يو_سيفير_GET_تشيكبوينت_BY_ID": "langchain_neo4j.checkpoint.aio.CYPHER_GET_CHECKPOINT_BY_ID",
    "مكتبة_تشيكبوينت_يو_سيفير_GET_لاتيست_تشيكبوينت": "langchain_neo4j.checkpoint.aio.CYPHER_GET_LATEST_CHECKPOINT",
    "مكتبة_تشيكبوينت_يو_سيفير_GET_وريتيس": "langchain_neo4j.checkpoint.aio.CYPHER_GET_WRITES",
    "مكتبة_تشيكبوينت_يو_سيفير_LINK_بارينت_تشيكبوينت": "langchain_neo4j.checkpoint.aio.CYPHER_LINK_PARENT_CHECKPOINT",
    "مكتبة_تشيكبوينت_يو_سيفير_LIST_تشيكبوينتس": "langchain_neo4j.checkpoint.aio.CYPHER_LIST_CHECKPOINTS",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_MAIN_برانتش": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_MAIN_BRANCH",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_برانتش_NAME_INDEX": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_BRANCH_NAME_INDEX",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_برانتش_كونسترينت": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_BRANCH_CONSTRAINT",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_تشانيل_STATE_كونسترينت": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_CHANNEL_STATE_CONSTRAINT",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_تشيكبوينت_ID_INDEX": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_CHECKPOINT_ID_INDEX",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_تشيكبوينت_كريتيد_INDEX": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_CHECKPOINT_CREATED_INDEX",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_تشيكبوينت_كونسترينت": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_CHECKPOINT_CONSTRAINT",
    "مكتبة_تشيكبوينت_يو_سيفير_إنشاء_ثريد_كونسترينت": "langchain_neo4j.checkpoint.aio.CYPHER_CREATE_THREAD_CONSTRAINT",
    "مكتبة_تشيكبوينت_يو_سيفير_احذف_ثريد": "langchain_neo4j.checkpoint.aio.CYPHER_DELETE_THREAD",
    "مكتبة_تشيكبوينت_يو_سيفير_احذف_ورفان_تشانيل_ستاتيس": "langchain_neo4j.checkpoint.aio.CYPHER_DELETE_ORPHAN_CHANNEL_STATES",
    "مكتبة_تشيكبوينت_يو_سيفير_ثريد_HAS_برانتشيس": "langchain_neo4j.checkpoint.aio.CYPHER_THREAD_HAS_BRANCHES",
    "مكتبة_تشيكبوينت_يو_سيفير_حدّث_برانتش_HEAD": "langchain_neo4j.checkpoint.aio.CYPHER_UPDATE_BRANCH_HEAD",
    "مكتبة_تشيكبوينت_يو_سيفير_وبسيرت_WRITE": "langchain_neo4j.checkpoint.aio.CYPHER_UPSERT_WRITE",
    "مكتبة_تشيكبوينت_يو_سيفير_وبسيرت_تشانيل_STATE": "langchain_neo4j.checkpoint.aio.CYPHER_UPSERT_CHANNEL_STATE",
    "مكتبة_تشيكبوينت_يو_سيفير_وبسيرت_تشيكبوينت_سيمبل": "langchain_neo4j.checkpoint.aio.CYPHER_UPSERT_CHECKPOINT_SIMPLE",
    "مكتبة_تشينس_جراف_قا_برومبتس_سيفير_QA_تيمبلات": "langchain_neo4j.chains.graph_qa.prompts.CYPHER_QA_TEMPLATE",
    "مكتبة_تشينس_جراف_قا_برومبتس_سيفير_جينيراتيون_تيمبلات": "langchain_neo4j.chains.graph_qa.prompts.CYPHER_GENERATION_TEMPLATE",
    "مكتبة_تشينس_جراف_قا_سيفير_فونكتيون_ريسبونس_سيستيم": "langchain_neo4j.chains.graph_qa.cypher.FUNCTION_RESPONSE_SYSTEM",
    "مكتبة_تشينس_جراف_قا_سيفير_ينتيرميديات_STEPS_KEY": "langchain_neo4j.chains.graph_qa.cypher.INTERMEDIATE_STEPS_KEY",
    "مكتبة_جراف_ترانسفورميرس_لم_افتراضي_NODE_TYPE": "langchain_neo4j.graph_transformers.llm.DEFAULT_NODE_TYPE",
    "مكتبة_جرافس_نيو_4_ج_جراف_BASE_ينتيتي_LABEL": "langchain_neo4j.graphs.neo4j_graph.BASE_ENTITY_LABEL",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_افتراضي_INDEX_TYPE": "langchain_neo4j.vectorstores.neo4j_vector.DEFAULT_INDEX_TYPE",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_افتراضي_ديستانك_ستراتيجي": "langchain_neo4j.vectorstores.neo4j_vector.DEFAULT_DISTANCE_STRATEGY",
    "مكتبة_فيكتورستوريس_نيو_4_ج_فيكتور_افتراضي_سيرتش_TYPE": "langchain_neo4j.vectorstores.neo4j_vector.DEFAULT_SEARCH_TYPE",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_DOT_ضرب": "langchain_neo4j.vectorstores.utils.DistanceStrategy.DOT_PRODUCT",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_MAX_INNER_ضرب": "langchain_neo4j.vectorstores.utils.DistanceStrategy.MAX_INNER_PRODUCT",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_جاكارد": "langchain_neo4j.vectorstores.utils.DistanceStrategy.JACCARD",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_كوسين": "langchain_neo4j.vectorstores.utils.DistanceStrategy.COSINE",
    "مكتبة_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_يوكليدين_ديستانك": "langchain_neo4j.vectorstores.utils.DistanceStrategy.EUCLIDEAN_DISTANCE",
}

IMPORT_MODULES = ['langchain_neo4j', 'langchain_neo4j.chains.graph_qa.cypher', 'langchain_neo4j.chains.graph_qa.cypher_utils', 'langchain_neo4j.chains.graph_qa.prompts', 'langchain_neo4j.chat_message_histories.neo4j', 'langchain_neo4j.checkpoint', 'langchain_neo4j.checkpoint.aio', 'langchain_neo4j.checkpoint.base', 'langchain_neo4j.graph_transformers.llm', 'langchain_neo4j.graphs.graph_document', 'langchain_neo4j.graphs.graph_store', 'langchain_neo4j.graphs.neo4j_graph', 'langchain_neo4j.query_constructors.neo4j', 'langchain_neo4j.vectorstores.neo4j_vector', 'langchain_neo4j.vectorstores.utils']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_neo4j)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_NEO4J_HELP = [
    "# langchain_neo4j - مكتبة langchain_neo4j للغة APL",
]

_LANGCHAIN_NEO4J_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_neo4j_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_NEO4J_CONSTS:
        return LANGCHAIN_NEO4J_CONSTS[word]
    if word in LANGCHAIN_NEO4J_FUNCS:
        return LANGCHAIN_NEO4J_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_NEO4J_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_NEO4J_TOKEN.sub(_langchain_neo4j_replace, text)
