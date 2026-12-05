"""مولّد تلقائياً — مكتبة onnx2torch_py313 لـ APL.

مكتبة onnx2torch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onnx2torch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONNX2TORCH_PY313_FUNCS = {
    "ونكس_2_تورتش_كونفيرتير_كونفيرت": "onnx2torch.converter.convert",
    "ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير": "onnx2torch.converter.InitializersContainer",
    "ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير_أضف_ينيتياليزير": "onnx2torch.converter.InitializersContainer.add_initializer",
    "ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير_فوروارد": "onnx2torch.converter.InitializersContainer.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_أدنى_أقصى_ونكس_أدنى_أقصى": "onnx2torch.node_converters.min_max.OnnxMinMax",
    "ونكس_2_تورتش_نود_كونفيرتيرس_أدنى_أقصى_ونكس_أدنى_أقصى_ابلي_ريدوكتيون": "onnx2torch.node_converters.min_max.OnnxMinMax.apply_reduction",
    "ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس": "onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise",
    "ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس_ابلي_ريدوكتيون": "onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise.apply_reduction",
    "ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس_فوروارد": "onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم": "onnx2torch.node_converters.arg_extrema.OnnxArgExtremum",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_فوروارد": "onnx2torch.node_converters.arg_extrema.OnnxArgExtremum.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_ولد": "onnx2torch.node_converters.arg_extrema.OnnxArgExtremumOld",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_ولد_فوروارد": "onnx2torch.node_converters.arg_extrema.OnnxArgExtremumOld.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_P_ري_LU": "onnx2torch.node_converters.activations.OnnxPReLU",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_P_ري_LU_فوروارد": "onnx2torch.node_converters.activations.OnnxPReLU.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_سوفتماكس_V_1_V_11": "onnx2torch.node_converters.activations.OnnxSoftmaxV1V11",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_سوفتماكس_V_1_V_11_فوروارد": "onnx2torch.node_converters.activations.OnnxSoftmaxV1V11.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_هارد_سيجمويد": "onnx2torch.node_converters.activations.OnnxHardSigmoid",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_هارد_سيجمويد_فوروارد": "onnx2torch.node_converters.activations.OnnxHardSigmoid.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_يرف": "onnx2torch.node_converters.activations.OnnxErf",
    "ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_يرف_فوروارد": "onnx2torch.node_converters.activations.OnnxErf.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_باتش_نورم_ونكس_باتش_نورم": "onnx2torch.node_converters.batch_norm.OnnxBatchNorm",
    "ونكس_2_تورتش_نود_كونفيرتيرس_باتش_نورم_ونكس_باتش_نورم_فوروارد": "onnx2torch.node_converters.batch_norm.OnnxBatchNorm.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بدّل_ونكس_بدّل": "onnx2torch.node_converters.transpose.OnnxTranspose",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بدّل_ونكس_بدّل_فوروارد": "onnx2torch.node_converters.transpose.OnnxTranspose.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_بو": "onnx2torch.node_converters.pow.OnnxPow",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_بو_فوروارد": "onnx2torch.node_converters.pow.OnnxPow.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_سقرت": "onnx2torch.node_converters.pow.OnnxSqrt",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_سقرت_فوروارد": "onnx2torch.node_converters.pow.OnnxSqrt.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بيناري_ماث_وبيراتيونس_ونكس_بيناري_ماث_وبيراتيون": "onnx2torch.node_converters.binary_math_operations.OnnxBinaryMathOperation",
    "ونكس_2_تورتش_نود_كونفيرتيرس_بيناري_ماث_وبيراتيونس_ونكس_بيناري_ماث_وبيراتيون_فوروارد": "onnx2torch.node_converters.binary_math_operations.OnnxBinaryMathOperation.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_توبك_ونكس_توب_K": "onnx2torch.node_converters.topk.OnnxTopK",
    "ونكس_2_تورتش_نود_كونفيرتيرس_توبك_ونكس_توب_K_فوروارد": "onnx2torch.node_converters.topk.OnnxTopK.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_تيل_ونكس_تيل": "onnx2torch.node_converters.tile.OnnxTile",
    "ونكس_2_تورتش_نود_كونفيرتيرس_تيل_ونكس_تيل_فوروارد": "onnx2torch.node_converters.tile.OnnxTile.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير": "onnx2torch.node_converters.gather.OnnxGather",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_ND": "onnx2torch.node_converters.gather.OnnxGatherND",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_ND_فوروارد": "onnx2torch.node_converters.gather.OnnxGatherND.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_شريحة_فروم_اكسيس": "onnx2torch.node_converters.gather.OnnxGather.slice_from_axis",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_فوروارد": "onnx2torch.node_converters.gather.OnnxGather.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_يليمينتس": "onnx2torch.node_converters.gather.OnnxGatherElements",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_يليمينتس_فوروارد": "onnx2torch.node_converters.gather.OnnxGatherElements.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول": "onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePool",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_فوروارد": "onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePool.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_ويث_كنون_ينبوت_شاب": "onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePoolWithKnownInputShape",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_ويث_كنون_ينبوت_شاب_فوروارد": "onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePoolWithKnownInputShape.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جيم_ونكس_جيم": "onnx2torch.node_converters.gemm.OnnxGemm",
    "ونكس_2_تورتش_نود_كونفيرتيرس_جيم_ونكس_جيم_فوروارد": "onnx2torch.node_converters.gemm.OnnxGemm.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ديناميك": "onnx2torch.node_converters.pad.OnnxPadDynamic",
    "ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ديناميك_فوروارد": "onnx2torch.node_converters.pad.OnnxPadDynamic.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك": "onnx2torch.node_converters.pad.OnnxPadStatic",
    "ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك_إنشاء_فروم_ونكس_بارامس": "onnx2torch.node_converters.pad.OnnxPadStatic.create_from_onnx_params",
    "ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك_فوروارد": "onnx2torch.node_converters.pad.OnnxPadStatic.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_دروباوت_ونكس_دروباوت_ديناميك": "onnx2torch.node_converters.dropout.OnnxDropoutDynamic",
    "ونكس_2_تورتش_نود_كونفيرتيرس_دروباوت_ونكس_دروباوت_ديناميك_فوروارد": "onnx2torch.node_converters.dropout.OnnxDropoutDynamic.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ديبث_إلى_سباك_ونكس_ديبث_إلى_سباك": "onnx2torch.node_converters.depth_to_space.OnnxDepthToSpace",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ديبث_إلى_سباك_ونكس_ديبث_إلى_سباك_فوروارد": "onnx2torch.node_converters.depth_to_space.OnnxDepthToSpace.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_راوندينجس_ونكس_راوند": "onnx2torch.node_converters.roundings.OnnxRound",
    "ونكس_2_تورتش_نود_كونفيرتيرس_راوندينجس_ونكس_راوند_فوروارد": "onnx2torch.node_converters.roundings.OnnxRound.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_كوردينات_ترانسفورماتيون_نمط_ونكس_اتر": "onnx2torch.node_converters.roialign.CoordinateTransformationModeOnnxAttr",
    "ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_كونفيرتير_ستشيما": "onnx2torch.node_converters.roialign.converter_schema",
    "ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_ونكس_روي_اليجن": "onnx2torch.node_converters.roialign.OnnxRoiAlign",
    "ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_ونكس_روي_اليجن_فوروارد": "onnx2torch.node_converters.roialign.OnnxRoiAlign.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_أضف_كونفيرتير": "onnx2torch.node_converters.registry.add_converter",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_جلب_كونفيرتير": "onnx2torch.node_converters.registry.get_converter",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_وبيراتيون_ديسكريبتيون": "onnx2torch.node_converters.registry.OperationDescription",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_ستاتيك_اكسيس": "onnx2torch.node_converters.reduce.OnnxReduceStaticAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_ستاتيك_اكسيس_فوروارد": "onnx2torch.node_converters.reduce.OnnxReduceStaticAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ديناميك_اكسيس": "onnx2torch.node_converters.reduce.OnnxReduceSumDynamicAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ديناميك_اكسيس_فوروارد": "onnx2torch.node_converters.reduce.OnnxReduceSumDynamicAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ستاتيك_اكسيس": "onnx2torch.node_converters.reduce.OnnxReduceSumStaticAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ستاتيك_اكسيس_فوروارد": "onnx2torch.node_converters.reduce.OnnxReduceSumStaticAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيبروكال_ونكس_ريسيبروكال": "onnx2torch.node_converters.reciprocal.OnnxReciprocal",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيبروكال_ونكس_ريسيبروكال_فوروارد": "onnx2torch.node_converters.reciprocal.OnnxReciprocal.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز": "onnx2torch.node_converters.resize.OnnxResize",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_V_10": "onnx2torch.node_converters.resize.OnnxResizeV10",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_V_10_فوروارد": "onnx2torch.node_converters.resize.OnnxResizeV10.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_فوروارد": "onnx2torch.node_converters.resize.OnnxResize.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريشاب_ونكس_ريشاب": "onnx2torch.node_converters.reshape.OnnxReshape",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ريشاب_ونكس_ريشاب_فوروارد": "onnx2torch.node_converters.reshape.OnnxReshape.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح": "onnx2torch.node_converters.flatten.OnnxFlatten",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح_فوروارد": "onnx2torch.node_converters.flatten.OnnxFlatten.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح_ميب_إنشاء_سيمبل_سطّح": "onnx2torch.node_converters.flatten.OnnxFlatten.maybe_create_simple_flatten",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ريدوكتيون_ونكس_اتر": "onnx2torch.node_converters.scatter_nd.ReductionOnnxAttr",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ونكس_سكاتير_ND": "onnx2torch.node_converters.scatter_nd.OnnxScatterND",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ونكس_سكاتير_ND_فوروارد": "onnx2torch.node_converters.scatter_nd.OnnxScatterND.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس": "onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس_فوروارد": "onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس_هل_يمبتي_اكسيس": "onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes.is_empty_axes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ستاتيك_اكسيس": "onnx2torch.node_converters.squeeze.OnnxSqueezeStaticAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ستاتيك_اكسيس_فوروارد": "onnx2torch.node_converters.squeeze.OnnxSqueezeStaticAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شاب_ونكس_شاب": "onnx2torch.node_converters.shape.OnnxShape",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شاب_ونكس_شاب_فوروارد": "onnx2torch.node_converters.shape.OnnxShape.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة": "onnx2torch.node_converters.slice.OnnxSlice",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_V_9": "onnx2torch.node_converters.slice.OnnxSliceV9",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_V_9_فوروارد": "onnx2torch.node_converters.slice.OnnxSliceV9.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_فوروارد": "onnx2torch.node_converters.slice.OnnxSlice.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ضرب_مصفوفات_ونكس_مات_مول": "onnx2torch.node_converters.matmul.OnnxMatMul",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ضرب_مصفوفات_ونكس_مات_مول_فوروارد": "onnx2torch.node_converters.matmul.OnnxMatMul.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_فونكتيونس_ونكس_فونكتيون": "onnx2torch.node_converters.functions.OnnxFunction",
    "ونكس_2_تورتش_نود_كونفيرتيرس_فونكتيونس_ونكس_فونكتيون_فوروارد": "onnx2torch.node_converters.functions.OnnxFunction.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم": "onnx2torch.node_converters.split.OnnxSplit",
    "ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_13": "onnx2torch.node_converters.split.OnnxSplit13",
    "ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_13_فوروارد": "onnx2torch.node_converters.split.OnnxSplit13.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_فوروارد": "onnx2torch.node_converters.split.OnnxSplit.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كاست_ونكس_كاست": "onnx2torch.node_converters.cast.OnnxCast",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كاست_ونكس_كاست_فوروارد": "onnx2torch.node_converters.cast.OnnxCast.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كليب_ونكس_كليب": "onnx2torch.node_converters.clip.OnnxClip",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كليب_ونكس_كليب_فوروارد": "onnx2torch.node_converters.clip.OnnxClip.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كومباريسونس_ونكس_كومبار": "onnx2torch.node_converters.comparisons.OnnxCompare",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كومباريسونس_ونكس_كومبار_فوروارد": "onnx2torch.node_converters.comparisons.OnnxCompare.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كومسوم_ونكس_كوم_مجموع": "onnx2torch.node_converters.cumsum.OnnxCumSum",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كومسوم_ونكس_كوم_مجموع_فوروارد": "onnx2torch.node_converters.cumsum.OnnxCumSum.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_من_شاب_ونكس_كونستانت_من_شاب": "onnx2torch.node_converters.constant_of_shape.OnnxConstantOfShape",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_من_شاب_ونكس_كونستانت_من_شاب_فوروارد": "onnx2torch.node_converters.constant_of_shape.OnnxConstantOfShape.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_ونكس_كونستانت": "onnx2torch.node_converters.constant.OnnxConstant",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_ونكس_كونستانت_فوروارد": "onnx2torch.node_converters.constant.OnnxConstant.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونكات_ونكس_كونكات": "onnx2torch.node_converters.concat.OnnxConcat",
    "ونكس_2_تورتش_نود_كونفيرتيرس_كونكات_ونكس_كونكات_فوروارد": "onnx2torch.node_converters.concat.OnnxConcat.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_لوجيكال": "onnx2torch.node_converters.logical.OnnxLogical",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_لوجيكال_فوروارد": "onnx2torch.node_converters.logical.OnnxLogical.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_نوت": "onnx2torch.node_converters.logical.OnnxNot",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_نوت_فوروارد": "onnx2torch.node_converters.logical.OnnxNot.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_ونكس_لير_نورم": "onnx2torch.node_converters.layer_norm.OnnxLayerNorm",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_ونكس_لير_نورم_فوروارد": "onnx2torch.node_converters.layer_norm.OnnxLayerNorm.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_متوسط_ونكس_متوسط": "onnx2torch.node_converters.mean.OnnxMean",
    "ونكس_2_تورتش_نود_كونفيرتيرس_متوسط_ونكس_متوسط_ابلي_ريدوكتيون": "onnx2torch.node_converters.mean.OnnxMean.apply_reduction",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مجموع_ونكس_مجموع": "onnx2torch.node_converters.sum.OnnxSum",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مجموع_ونكس_مجموع_ابلي_ريدوكتيون": "onnx2torch.node_converters.sum.OnnxSum.apply_reduction",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مدى_ونكس_مدى": "onnx2torch.node_converters.range.OnnxRange",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مدى_ونكس_مدى_فوروارد": "onnx2torch.node_converters.range.OnnxRange.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مود_ونكس_مود": "onnx2torch.node_converters.mod.OnnxMod",
    "ونكس_2_تورتش_نود_كونفيرتيرس_مود_ونكس_مود_فوروارد": "onnx2torch.node_converters.mod.OnnxMod.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نمس_ونكس_نون_أقصى_سوبريسيون": "onnx2torch.node_converters.nms.OnnxNonMaxSuppression",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نمس_ونكس_نون_أقصى_سوبريسيون_فوروارد": "onnx2torch.node_converters.nms.OnnxNonMaxSuppression.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نونزيرو_ونكس_نون_زيرو": "onnx2torch.node_converters.nonzero.OnnxNonZero",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نونزيرو_ونكس_نون_زيرو_فوروارد": "onnx2torch.node_converters.nonzero.OnnxNonZero.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نيج_ونكس_نيج": "onnx2torch.node_converters.neg.OnnxNeg",
    "ونكس_2_تورتش_نود_كونفيرتيرس_نيج_ونكس_نيج_فوروارد": "onnx2torch.node_converters.neg.OnnxNeg.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ديناميك_اكسيس": "onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeDynamicAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ديناميك_اكسيس_فوروارد": "onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeDynamicAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ستاتيك_اكسيس": "onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeStaticAxes",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ستاتيك_اكسيس_فوروارد": "onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeStaticAxes.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_وهير_ونكس_وهير": "onnx2torch.node_converters.where.OnnxWhere",
    "ونكس_2_تورتش_نود_كونفيرتيرس_وهير_ونكس_وهير_فوروارد": "onnx2torch.node_converters.where.OnnxWhere.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ي_ليك_ونكس_ي_ليك": "onnx2torch.node_converters.eye_like.OnnxEyeLike",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ي_ليك_ونكس_ي_ليك_فوروارد": "onnx2torch.node_converters.eye_like.OnnxEyeLike.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يدينتيتي_ونكس_انسخ_يدينتيتي": "onnx2torch.node_converters.identity.OnnxCopyIdentity",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يدينتيتي_ونكس_انسخ_يدينتيتي_فوروارد": "onnx2torch.node_converters.identity.OnnxCopyIdentity.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يسنان_ونكس_هل_نا_N": "onnx2torch.node_converters.isnan.OnnxIsNaN",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يسنان_ونكس_هل_نا_N_فوروارد": "onnx2torch.node_converters.isnan.OnnxIsNaN.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يسينف_ونكس_هل_ينف": "onnx2torch.node_converters.isinf.OnnxIsInf",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يسينف_ونكس_هل_ينف_فوروارد": "onnx2torch.node_converters.isinf.OnnxIsInf.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يكسباند_ونكس_يكسباند": "onnx2torch.node_converters.expand.OnnxExpand",
    "ونكس_2_تورتش_نود_كونفيرتيرس_يكسباند_ونكس_يكسباند_فوروارد": "onnx2torch.node_converters.expand.OnnxExpand.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ينستانك_نورم_ونكس_ينستانك_نورم": "onnx2torch.node_converters.instance_norm.OnnxInstanceNorm",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ينستانك_نورم_ونكس_ينستانك_نورم_فوروارد": "onnx2torch.node_converters.instance_norm.OnnxInstanceNorm.forward",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ينسوم_ونكس_ينسوم": "onnx2torch.node_converters.einsum.OnnxEinsum",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ينسوم_ونكس_ينسوم_فوروارد": "onnx2torch.node_converters.einsum.OnnxEinsum.forward",
    "ونكس_2_تورتش_وتيلس_بادينج_هل_متماثل_ونكس_بادينج": "onnx2torch.utils.padding.is_symmetric_onnx_padding",
    "ونكس_2_تورتش_وتيلس_بادينج_ونكس_اوتو_حشو_إلى_تورتش_بادينج": "onnx2torch.utils.padding.onnx_auto_pad_to_torch_padding",
    "ونكس_2_تورتش_وتيلس_دتيب_ونكس_دتيب_إلى_تورتش_دتيب": "onnx2torch.utils.dtype.onnx_dtype_to_torch_dtype",
    "ونكس_2_تورتش_وتيلس_دتيب_ونكس_دتيب_إلى_نومبي_دتيب": "onnx2torch.utils.dtype.onnx_dtype_to_numpy_dtype",
    "ونكس_2_تورتش_وتيلس_ساف_شاب_ينفيرينك_ساف_شاب_ينفيرينك": "onnx2torch.utils.safe_shape_inference.safe_shape_inference",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_افتراضي_يكسبورت_إلى_ونكس": "onnx2torch.utils.custom_export_to_onnx.DefaultExportToOnnx",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_افتراضي_يكسبورت_إلى_ونكس_سيمبوليك": "onnx2torch.utils.custom_export_to_onnx.DefaultExportToOnnx.symbolic",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس": "onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_باكوارد": "onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.backward",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_سيمبوليك": "onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.symbolic",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_فوروارد": "onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.forward",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_يكسبورت": "onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.export",
    "ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_ونكس_إلى_تورتش_مودول_ويث_كوستوم_يكسبورت": "onnx2torch.utils.custom_export_to_onnx.OnnxToTorchModuleWithCustomExport",
    "ونكس_2_تورتش_وتيلس_كومون_جلب_شاب_فروم_قيمة_معلومات": "onnx2torch.utils.common.get_shape_from_value_info",
    "ونكس_2_تورتش_وتيلس_كومون_جلب_كونست_قيمة": "onnx2torch.utils.common.get_const_value",
    "ونكس_2_تورتش_وتيلس_كومون_جلب_ونكس_فيرسيون": "onnx2torch.utils.common.get_onnx_version",
    "ونكس_2_تورتش_وتيلس_كومون_وبيراتيون_كونفيرتير_نتيجة": "onnx2torch.utils.common.OperationConverterResult",
    "ونكس_2_تورتش_وتيلس_كومون_ولد_ستيل_برودكاست": "onnx2torch.utils.common.old_style_broadcast",
    "ونكس_2_تورتش_وتيلس_كومون_ونكس_إلى_تورتش_مودول": "onnx2torch.utils.common.OnnxToTorchModule",
    "ونكس_2_تورتش_وتيلس_كومون_ونكس_مابينج": "onnx2torch.utils.common.OnnxMapping",
    "ونكس_2_تورتش_وتيلس_كومون_ونكس_مابينج_فروم_نود": "onnx2torch.utils.common.onnx_mapping_from_node",
    "ونكس_2_تورتش_وتيلس_ينديسيس_وبكاست_ينديسيس": "onnx2torch.utils.indices.upcast_indices",
    "ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور": "onnx2torch.onnx_tensor.OnnxTensor",
    "ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_إلى_تورتش": "onnx2torch.onnx_tensor.OnnxTensor.to_torch",
    "ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_إلى_نومبي": "onnx2torch.onnx_tensor.OnnxTensor.to_numpy",
    "ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_فروم_تورتش": "onnx2torch.onnx_tensor.OnnxTensor.from_torch",
    "ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_فروم_نومبي": "onnx2torch.onnx_tensor.OnnxTensor.from_numpy",
    "ونكس_2_تورتش_ونكس_جراف_قيمة_نوع": "onnx2torch.onnx_graph.ValueType",
    "ونكس_2_تورتش_ونكس_جراف_ونكس_جراف": "onnx2torch.onnx_graph.OnnxGraph",
    "ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_جينيرات_نود_اسم": "onnx2torch.onnx_graph.OnnxGraph.generate_node_name",
    "ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_قيمة_اس_نود_اوتبوت": "onnx2torch.onnx_graph.OnnxGraph.value_as_node_output",
    "ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_قيمة_نوع": "onnx2torch.onnx_graph.OnnxGraph.value_type",
    "ونكس_2_تورتش_ونكس_نود_ونكس_نود": "onnx2torch.onnx_node.OnnxNode",
}

ONNX2TORCH_PY313_CONSTS = {
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_AXIS": "onnx2torch.node_converters.arg_extrema.DEFAULT_AXIS",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_سيليكت_LAST_INDEX": "onnx2torch.node_converters.arg_extrema.DEFAULT_SELECT_LAST_INDEX",
    "ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_كيبديمس": "onnx2torch.node_converters.arg_extrema.DEFAULT_KEEPDIMS",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_AXIS_افتراضي_VALUE": "onnx2torch.node_converters.layer_norm.AXIS_DEFAULT_VALUE",
    "ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_يبسيلون_افتراضي_VALUE": "onnx2torch.node_converters.layer_norm.EPSILON_DEFAULT_VALUE",
}

IMPORT_MODULES = ['onnx2torch', 'onnx2torch.converter', 'onnx2torch.node_converters.activations', 'onnx2torch.node_converters.arg_extrema', 'onnx2torch.node_converters.base_element_wise', 'onnx2torch.node_converters.batch_norm', 'onnx2torch.node_converters.binary_math_operations', 'onnx2torch.node_converters.cast', 'onnx2torch.node_converters.clip', 'onnx2torch.node_converters.comparisons', 'onnx2torch.node_converters.concat', 'onnx2torch.node_converters.constant', 'onnx2torch.node_converters.constant_of_shape', 'onnx2torch.node_converters.cumsum', 'onnx2torch.node_converters.depth_to_space', 'onnx2torch.node_converters.dropout', 'onnx2torch.node_converters.einsum', 'onnx2torch.node_converters.expand', 'onnx2torch.node_converters.eye_like', 'onnx2torch.node_converters.flatten', 'onnx2torch.node_converters.functions', 'onnx2torch.node_converters.gather', 'onnx2torch.node_converters.gemm', 'onnx2torch.node_converters.global_average_pool', 'onnx2torch.node_converters.identity', 'onnx2torch.node_converters.instance_norm', 'onnx2torch.node_converters.isinf', 'onnx2torch.node_converters.isnan', 'onnx2torch.node_converters.layer_norm', 'onnx2torch.node_converters.logical', 'onnx2torch.node_converters.matmul', 'onnx2torch.node_converters.mean', 'onnx2torch.node_converters.min_max', 'onnx2torch.node_converters.mod', 'onnx2torch.node_converters.neg', 'onnx2torch.node_converters.nms', 'onnx2torch.node_converters.nonzero', 'onnx2torch.node_converters.pad', 'onnx2torch.node_converters.pow', 'onnx2torch.node_converters.range', 'onnx2torch.node_converters.reciprocal', 'onnx2torch.node_converters.reduce', 'onnx2torch.node_converters.registry', 'onnx2torch.node_converters.reshape', 'onnx2torch.node_converters.resize', 'onnx2torch.node_converters.roialign', 'onnx2torch.node_converters.roundings', 'onnx2torch.node_converters.scatter_nd', 'onnx2torch.node_converters.shape', 'onnx2torch.node_converters.slice', 'onnx2torch.node_converters.split', 'onnx2torch.node_converters.squeeze', 'onnx2torch.node_converters.sum', 'onnx2torch.node_converters.tile', 'onnx2torch.node_converters.topk', 'onnx2torch.node_converters.transpose', 'onnx2torch.node_converters.unsqueeze', 'onnx2torch.node_converters.where', 'onnx2torch.onnx_graph', 'onnx2torch.onnx_node', 'onnx2torch.onnx_tensor', 'onnx2torch.utils.common', 'onnx2torch.utils.custom_export_to_onnx', 'onnx2torch.utils.dtype', 'onnx2torch.utils.indices', 'onnx2torch.utils.padding', 'onnx2torch.utils.safe_shape_inference']
IMPORT_CHECK = r"(?<![\w.])(?:onnx2torch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONNX2TORCH_PY313_HELP = [
    "# onnx2torch_py313 - مكتبة onnx2torch للغة APL",
]

_ONNX2TORCH_PY313_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onnx2torch_py313_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONNX2TORCH_PY313_CONSTS:
        return ONNX2TORCH_PY313_CONSTS[word]
    if word in ONNX2TORCH_PY313_FUNCS:
        return ONNX2TORCH_PY313_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONNX2TORCH_PY313_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONNX2TORCH_PY313_TOKEN.sub(_onnx2torch_py313_replace, text)
