# src/config/template_config.py
from src.models.set_1 import Set1ExtractionModel, Set1RenderModel, Set1StructuredOutputSupervisor
from src.models.set_2 import Set2ExtractionModel, Set2RenderModel, Set2StructuredOutputSupervisor
from src.models.set_3 import Set3ExtractionModel, Set3RenderModel, Set3StructuredOutputSupervisor
from src.models.set_4 import Set4ExtractionModel, Set4RenderModel, Set4StructuredOutputSupervisor
from src.models.set_5 import Set5ExtractionModel, Set5RenderModel, Set5StructuredOutputSupervisor
from src.models.set_6 import Set6ExtractionModel, Set6RenderModel, Set6StructuredOutputSupervisor
from src.models.set_7 import Set7ExtractionModel, Set7RenderModel, Set7StructuredOutputSupervisor
from src.models.set_8 import Set8ExtractionModel, Set8RenderModel, Set8StructuredOutputSupervisor
from src.models.set_9 import Set9ExtractionModel, Set9RenderModel, Set9StructuredOutputSupervisor
from src.models.set_10 import Set10ExtractionModel, Set10RenderModel, Set10StructuredOutputSupervisor
from src.models.set_11 import Set11ExtractionModel, Set11RenderModel, Set11StructuredOutputSupervisor
from src.models.set_12 import Set12ExtractionModel, Set12RenderModel, Set12StructuredOutputSupervisor

# src/config/template_config.py
TEMPLATE_SETS = {
    "Set 1": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_stmt_gmp", 
            "dir_cofa", 
            "dir_ra"
            ],
        "data_extraction_model": Set1ExtractionModel,
        "render_model": Set1RenderModel,
        "structured_output_supervisor": Set1StructuredOutputSupervisor,
        "tags": [
            "fabricante_razon_social",
            "fei_duns",
            "direccion_site"
        ],
    },

    "Set 2": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "tipo_material", 
            "nombre_material", 
            "codigo_material", 
            "producto_uso", 
            "codigo_producto", 
            "paises_comercializacion"
            ],
        "data_extraction_model": Set2ExtractionModel,
        "render_model": Set2RenderModel,
        "structured_output_supervisor": Set2StructuredOutputSupervisor,
        "tags": [
            "tipo_material",
            "nombre_material",
            "codigo_material",
            "producto_uso",
            "codigo_producto",
            "paises_comercializacion"
        ],
    },

    "Set 3": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_et", "dir_cofa", 
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_ra", 
            "dir_ma", 
            "dir_ma_validacion"
            ],
        "data_extraction_model": Set3ExtractionModel,
        "render_model": Set3RenderModel,
        "structured_output_supervisor": Set3StructuredOutputSupervisor,
        "tags": [
            "concepto_especificaciones_tecnicas",
            "obs_especificaciones_tecnicas",
            "concepto_coa",
            "obs_coa",
            "concepto_metodo_analitico",
            "obs_metodo_analitico",
            "concepto_muestras_lotes",
            "obs_muestras_lotes"
        ],
    },

    "Set 4": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_stmt_impurezas_elem"
            ],
        "data_extraction_model": Set4ExtractionModel,
        "render_model": Set4RenderModel,
        "structured_output_supervisor": Set4StructuredOutputSupervisor,
        "tags": [
            "concepto_impurezas_proceso",
            "obs_impurezas_proceso"
        ],
    },

    "Set 5": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_estandar_prim", 
            "dir_ra_ws"
            ],
        "data_extraction_model": Set5ExtractionModel,
        "render_model": Set5RenderModel,
        "structured_output_supervisor": Set5StructuredOutputSupervisor,
        "tags": [
            "concepto_estandar_trabajo",
            "obs_estandar_trabajo"
        ],
    },

    "Set 6": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_msds", 
            "dir_stmt_compendio", 
            "dir_stmt_melamina", 
            "dir_patente", 
            "dir_stmt_bse_tse", 
            "dir_stmt_impurezas_elem", 
            "dir_stmt_impurezas_elem_risk", 
            "dir_stmt_ogm", 
            "dir_stmt_solventes_residuales", 
            "dir_stmt_alergenos", 
            "dir_stmt_botanica", 
            "dir_stmt_pesticidas", 
            "dir_stmt_debarment", 
            "dir_stmt_gmp", 
            "dir_stmt_nitrosaminas", 
            "dir_stmt_3rd_parte_iso", 
            "dir_stmt_3rd_parte_HACCP", 
            "dir_stmt_3rd_parte_FSSC"
            ],
        "data_extraction_model": Set6ExtractionModel,
        "render_model": Set6RenderModel,
        "structured_output_supervisor": Set6StructuredOutputSupervisor,
        "tags": [
            "concepto_msds",
            "obs_msds",
            "concepto_melamina",
            "obs_melamina",
            "concepto_bse_tse",
            "obs_bse_tse",
            "concepto_impurezas_elementales",
            "obs_impurezas_elementales",
            "concepto_riesgo_impurezas",
            "obs_riesgo_impurezas",
            "concepto_ogm",
            "obs_ogm",
            "concepto_solventes_residuales",
            "obs_solventes_residuales",
            "concepto_alergenos",
            "obs_alergenos",
            "concepto_certificacion_botanica",
            "obs_certificacion_botanica",
            "concepto_pesticidas",
            "obs_pesticidas",
            "concepto_debarment",
            "obs_debarment",
            "concepto_certificacion_3partes",
            "obs_certificacion_3partes",
            "concepto_nitrosaminas",
            "obs_nitrosaminas"
        ],
    },

    "Set 7": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_FDA_DMF_database"
            ],
        "data_extraction_model": Set7ExtractionModel,
        "render_model": Set7RenderModel,
        "structured_output_supervisor": Set7StructuredOutputSupervisor,
        "tags": [
            "concepto_dmf_open",
            "obs_dmf_open",
            "concepto_inspecciones_fda",
            "obs_inspecciones_fda"
        ],
    },

    "Set 8": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_et", 
            "dir_ra", 
            "dir_stmt_impurezas_elem"
            ],
        "data_extraction_model": Set8ExtractionModel,
        "render_model": Set8RenderModel,
        "structured_output_supervisor": Set8StructuredOutputSupervisor,
        "tags": [
            "concepto_ruta_sintesis",
            "obs_ruta_sintesis"
        ],
    },

    "Set 9": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_patente"
            ],
        "data_extraction_model": Set9ExtractionModel,
        "render_model": Set9RenderModel,
        "structured_output_supervisor": Set9StructuredOutputSupervisor,
        "tags": [
            "concepto_patente",
            "obs_patente"
        ],
    },

    "Set 10": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_stmt_gmp", 
            "dir_stmt_3rd_parte_iso", 
            "dir_stmt_3rd_parte_HACCP", 
            "dir_stmt_3rd_parte_FSSC"
            ],
        "data_extraction_model": Set10ExtractionModel,
        "render_model": Set10RenderModel,
        "structured_output_supervisor": Set10StructuredOutputSupervisor,
        "tags": [
            "concepto_certificacion_calidad",
            "obs_certificacion_calidad"
        ],
    },

    "Set 11": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_DMF", 
            "dir_DMF_sustitutito", 
            "dir_FDA_GDUFA"
            ],
        "data_extraction_model": Set11ExtractionModel,
        "render_model": Set11RenderModel,
        "structured_output_supervisor": Set11StructuredOutputSupervisor,
        "tags": [
            "concepto_gdufa",
            "obs_gdufa"
        ],
    },

    "Set 12": {
        "human_message_prompt": "",
        "doc_dir_list": [
            "dir_CEP"
            ],
        "data_extraction_model": Set12ExtractionModel,
        "render_model": Set12RenderModel,
        "structured_output_supervisor": Set12StructuredOutputSupervisor,
        "tags": [
            "concepto_cep",
            "obs_cep"
        ],
    },
}
