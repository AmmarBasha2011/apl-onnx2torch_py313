# مكتبة onnx2torch_py313 للغة APL

مكتبة onnx2torch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onnx2torch`.

## التثبيت

```
عمار مكتبة تحميل onnx2torch_py313
```

أو من داخل مشروعك:

```apl
استورد onnx2torch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onnx2torch`، فلازم تكون متسطبة:

```
pip install onnx2torch-py313
```

## الكلمات اللي بتضيفها

**197 عنصراً عربياً** (الدوال: 192، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونكس_2_تورتش_كونفيرتير_كونفيرت` | `onnx2torch.converter.convert` | دالة |
| `ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير` | `onnx2torch.converter.InitializersContainer` | دالة |
| `ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير_أضف_ينيتياليزير` | `onnx2torch.converter.InitializersContainer.add_initializer` | دالة |
| `ونكس_2_تورتش_كونفيرتير_ينيتياليزيرس_كونتينير_فوروارد` | `onnx2torch.converter.InitializersContainer.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_أدنى_أقصى_ونكس_أدنى_أقصى` | `onnx2torch.node_converters.min_max.OnnxMinMax` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_أدنى_أقصى_ونكس_أدنى_أقصى_ابلي_ريدوكتيون` | `onnx2torch.node_converters.min_max.OnnxMinMax.apply_reduction` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس` | `onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس_ابلي_ريدوكتيون` | `onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise.apply_reduction` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_أساس_يليمينت_ويس_ونكس_أساس_يليمينت_ويس_فوروارد` | `onnx2torch.node_converters.base_element_wise.OnnxBaseElementWise.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم` | `onnx2torch.node_converters.arg_extrema.OnnxArgExtremum` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_فوروارد` | `onnx2torch.node_converters.arg_extrema.OnnxArgExtremum.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_ولد` | `onnx2torch.node_converters.arg_extrema.OnnxArgExtremumOld` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_ونكس_ارج_يكستريموم_ولد_فوروارد` | `onnx2torch.node_converters.arg_extrema.OnnxArgExtremumOld.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_P_ري_LU` | `onnx2torch.node_converters.activations.OnnxPReLU` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_P_ري_LU_فوروارد` | `onnx2torch.node_converters.activations.OnnxPReLU.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_سوفتماكس_V_1_V_11` | `onnx2torch.node_converters.activations.OnnxSoftmaxV1V11` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_سوفتماكس_V_1_V_11_فوروارد` | `onnx2torch.node_converters.activations.OnnxSoftmaxV1V11.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_هارد_سيجمويد` | `onnx2torch.node_converters.activations.OnnxHardSigmoid` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_هارد_سيجمويد_فوروارد` | `onnx2torch.node_converters.activations.OnnxHardSigmoid.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_يرف` | `onnx2torch.node_converters.activations.OnnxErf` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_اكتيفاتيونس_ونكس_يرف_فوروارد` | `onnx2torch.node_converters.activations.OnnxErf.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_باتش_نورم_ونكس_باتش_نورم` | `onnx2torch.node_converters.batch_norm.OnnxBatchNorm` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_باتش_نورم_ونكس_باتش_نورم_فوروارد` | `onnx2torch.node_converters.batch_norm.OnnxBatchNorm.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بدّل_ونكس_بدّل` | `onnx2torch.node_converters.transpose.OnnxTranspose` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بدّل_ونكس_بدّل_فوروارد` | `onnx2torch.node_converters.transpose.OnnxTranspose.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_بو` | `onnx2torch.node_converters.pow.OnnxPow` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_بو_فوروارد` | `onnx2torch.node_converters.pow.OnnxPow.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_سقرت` | `onnx2torch.node_converters.pow.OnnxSqrt` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بو_ونكس_سقرت_فوروارد` | `onnx2torch.node_converters.pow.OnnxSqrt.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بيناري_ماث_وبيراتيونس_ونكس_بيناري_ماث_وبيراتيون` | `onnx2torch.node_converters.binary_math_operations.OnnxBinaryMathOperation` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_بيناري_ماث_وبيراتيونس_ونكس_بيناري_ماث_وبيراتيون_فوروارد` | `onnx2torch.node_converters.binary_math_operations.OnnxBinaryMathOperation.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_توبك_ونكس_توب_K` | `onnx2torch.node_converters.topk.OnnxTopK` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_توبك_ونكس_توب_K_فوروارد` | `onnx2torch.node_converters.topk.OnnxTopK.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_تيل_ونكس_تيل` | `onnx2torch.node_converters.tile.OnnxTile` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_تيل_ونكس_تيل_فوروارد` | `onnx2torch.node_converters.tile.OnnxTile.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير` | `onnx2torch.node_converters.gather.OnnxGather` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_ND` | `onnx2torch.node_converters.gather.OnnxGatherND` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_ND_فوروارد` | `onnx2torch.node_converters.gather.OnnxGatherND.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_شريحة_فروم_اكسيس` | `onnx2torch.node_converters.gather.OnnxGather.slice_from_axis` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_فوروارد` | `onnx2torch.node_converters.gather.OnnxGather.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_يليمينتس` | `onnx2torch.node_converters.gather.OnnxGatherElements` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جاثير_ونكس_جاثير_يليمينتس_فوروارد` | `onnx2torch.node_converters.gather.OnnxGatherElements.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول` | `onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePool` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_فوروارد` | `onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePool.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_ويث_كنون_ينبوت_شاب` | `onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePoolWithKnownInputShape` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جلوبال_متوسط_بول_ونكس_جلوبال_متوسط_بول_ويث_كنون_ينبوت_شاب_فوروارد` | `onnx2torch.node_converters.global_average_pool.OnnxGlobalAveragePoolWithKnownInputShape.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جيم_ونكس_جيم` | `onnx2torch.node_converters.gemm.OnnxGemm` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_جيم_ونكس_جيم_فوروارد` | `onnx2torch.node_converters.gemm.OnnxGemm.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ديناميك` | `onnx2torch.node_converters.pad.OnnxPadDynamic` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ديناميك_فوروارد` | `onnx2torch.node_converters.pad.OnnxPadDynamic.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك` | `onnx2torch.node_converters.pad.OnnxPadStatic` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك_إنشاء_فروم_ونكس_بارامس` | `onnx2torch.node_converters.pad.OnnxPadStatic.create_from_onnx_params` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_حشو_ونكس_حشو_ستاتيك_فوروارد` | `onnx2torch.node_converters.pad.OnnxPadStatic.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_دروباوت_ونكس_دروباوت_ديناميك` | `onnx2torch.node_converters.dropout.OnnxDropoutDynamic` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_دروباوت_ونكس_دروباوت_ديناميك_فوروارد` | `onnx2torch.node_converters.dropout.OnnxDropoutDynamic.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ديبث_إلى_سباك_ونكس_ديبث_إلى_سباك` | `onnx2torch.node_converters.depth_to_space.OnnxDepthToSpace` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ديبث_إلى_سباك_ونكس_ديبث_إلى_سباك_فوروارد` | `onnx2torch.node_converters.depth_to_space.OnnxDepthToSpace.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_راوندينجس_ونكس_راوند` | `onnx2torch.node_converters.roundings.OnnxRound` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_راوندينجس_ونكس_راوند_فوروارد` | `onnx2torch.node_converters.roundings.OnnxRound.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_كوردينات_ترانسفورماتيون_نمط_ونكس_اتر` | `onnx2torch.node_converters.roialign.CoordinateTransformationModeOnnxAttr` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_كونفيرتير_ستشيما` | `onnx2torch.node_converters.roialign.converter_schema` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_ونكس_روي_اليجن` | `onnx2torch.node_converters.roialign.OnnxRoiAlign` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_روياليجن_ونكس_روي_اليجن_فوروارد` | `onnx2torch.node_converters.roialign.OnnxRoiAlign.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_أضف_كونفيرتير` | `onnx2torch.node_converters.registry.add_converter` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_جلب_كونفيرتير` | `onnx2torch.node_converters.registry.get_converter` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريجيستري_وبيراتيون_ديسكريبتيون` | `onnx2torch.node_converters.registry.OperationDescription` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_ستاتيك_اكسيس` | `onnx2torch.node_converters.reduce.OnnxReduceStaticAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_ستاتيك_اكسيس_فوروارد` | `onnx2torch.node_converters.reduce.OnnxReduceStaticAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ديناميك_اكسيس` | `onnx2torch.node_converters.reduce.OnnxReduceSumDynamicAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ديناميك_اكسيس_فوروارد` | `onnx2torch.node_converters.reduce.OnnxReduceSumDynamicAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ستاتيك_اكسيس` | `onnx2torch.node_converters.reduce.OnnxReduceSumStaticAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريدوك_ونكس_ريدوك_مجموع_ستاتيك_اكسيس_فوروارد` | `onnx2torch.node_converters.reduce.OnnxReduceSumStaticAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيبروكال_ونكس_ريسيبروكال` | `onnx2torch.node_converters.reciprocal.OnnxReciprocal` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيبروكال_ونكس_ريسيبروكال_فوروارد` | `onnx2torch.node_converters.reciprocal.OnnxReciprocal.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز` | `onnx2torch.node_converters.resize.OnnxResize` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_V_10` | `onnx2torch.node_converters.resize.OnnxResizeV10` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_V_10_فوروارد` | `onnx2torch.node_converters.resize.OnnxResizeV10.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريسيز_ونكس_ريسيز_فوروارد` | `onnx2torch.node_converters.resize.OnnxResize.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريشاب_ونكس_ريشاب` | `onnx2torch.node_converters.reshape.OnnxReshape` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ريشاب_ونكس_ريشاب_فوروارد` | `onnx2torch.node_converters.reshape.OnnxReshape.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح` | `onnx2torch.node_converters.flatten.OnnxFlatten` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح_فوروارد` | `onnx2torch.node_converters.flatten.OnnxFlatten.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سطّح_ونكس_سطّح_ميب_إنشاء_سيمبل_سطّح` | `onnx2torch.node_converters.flatten.OnnxFlatten.maybe_create_simple_flatten` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ريدوكتيون_ونكس_اتر` | `onnx2torch.node_converters.scatter_nd.ReductionOnnxAttr` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ونكس_سكاتير_ND` | `onnx2torch.node_converters.scatter_nd.OnnxScatterND` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكاتير_ند_ونكس_سكاتير_ND_فوروارد` | `onnx2torch.node_converters.scatter_nd.OnnxScatterND.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس` | `onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس_فوروارد` | `onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ديناميك_اكسيس_هل_يمبتي_اكسيس` | `onnx2torch.node_converters.squeeze.OnnxSqueezeDynamicAxes.is_empty_axes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ستاتيك_اكسيس` | `onnx2torch.node_converters.squeeze.OnnxSqueezeStaticAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_سكويز_ونكس_سكويز_ستاتيك_اكسيس_فوروارد` | `onnx2torch.node_converters.squeeze.OnnxSqueezeStaticAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شاب_ونكس_شاب` | `onnx2torch.node_converters.shape.OnnxShape` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شاب_ونكس_شاب_فوروارد` | `onnx2torch.node_converters.shape.OnnxShape.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة` | `onnx2torch.node_converters.slice.OnnxSlice` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_V_9` | `onnx2torch.node_converters.slice.OnnxSliceV9` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_V_9_فوروارد` | `onnx2torch.node_converters.slice.OnnxSliceV9.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_شريحة_ونكس_شريحة_فوروارد` | `onnx2torch.node_converters.slice.OnnxSlice.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ضرب_مصفوفات_ونكس_مات_مول` | `onnx2torch.node_converters.matmul.OnnxMatMul` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ضرب_مصفوفات_ونكس_مات_مول_فوروارد` | `onnx2torch.node_converters.matmul.OnnxMatMul.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_فونكتيونس_ونكس_فونكتيون` | `onnx2torch.node_converters.functions.OnnxFunction` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_فونكتيونس_ونكس_فونكتيون_فوروارد` | `onnx2torch.node_converters.functions.OnnxFunction.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم` | `onnx2torch.node_converters.split.OnnxSplit` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_13` | `onnx2torch.node_converters.split.OnnxSplit13` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_13_فوروارد` | `onnx2torch.node_converters.split.OnnxSplit13.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_قسّم_ونكس_قسّم_فوروارد` | `onnx2torch.node_converters.split.OnnxSplit.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كاست_ونكس_كاست` | `onnx2torch.node_converters.cast.OnnxCast` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كاست_ونكس_كاست_فوروارد` | `onnx2torch.node_converters.cast.OnnxCast.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كليب_ونكس_كليب` | `onnx2torch.node_converters.clip.OnnxClip` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كليب_ونكس_كليب_فوروارد` | `onnx2torch.node_converters.clip.OnnxClip.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كومباريسونس_ونكس_كومبار` | `onnx2torch.node_converters.comparisons.OnnxCompare` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كومباريسونس_ونكس_كومبار_فوروارد` | `onnx2torch.node_converters.comparisons.OnnxCompare.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كومسوم_ونكس_كوم_مجموع` | `onnx2torch.node_converters.cumsum.OnnxCumSum` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كومسوم_ونكس_كوم_مجموع_فوروارد` | `onnx2torch.node_converters.cumsum.OnnxCumSum.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_من_شاب_ونكس_كونستانت_من_شاب` | `onnx2torch.node_converters.constant_of_shape.OnnxConstantOfShape` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_من_شاب_ونكس_كونستانت_من_شاب_فوروارد` | `onnx2torch.node_converters.constant_of_shape.OnnxConstantOfShape.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_ونكس_كونستانت` | `onnx2torch.node_converters.constant.OnnxConstant` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونستانت_ونكس_كونستانت_فوروارد` | `onnx2torch.node_converters.constant.OnnxConstant.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونكات_ونكس_كونكات` | `onnx2torch.node_converters.concat.OnnxConcat` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_كونكات_ونكس_كونكات_فوروارد` | `onnx2torch.node_converters.concat.OnnxConcat.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_لوجيكال` | `onnx2torch.node_converters.logical.OnnxLogical` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_لوجيكال_فوروارد` | `onnx2torch.node_converters.logical.OnnxLogical.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_نوت` | `onnx2torch.node_converters.logical.OnnxNot` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لوجيكال_ونكس_نوت_فوروارد` | `onnx2torch.node_converters.logical.OnnxNot.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_ونكس_لير_نورم` | `onnx2torch.node_converters.layer_norm.OnnxLayerNorm` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_ونكس_لير_نورم_فوروارد` | `onnx2torch.node_converters.layer_norm.OnnxLayerNorm.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_متوسط_ونكس_متوسط` | `onnx2torch.node_converters.mean.OnnxMean` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_متوسط_ونكس_متوسط_ابلي_ريدوكتيون` | `onnx2torch.node_converters.mean.OnnxMean.apply_reduction` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مجموع_ونكس_مجموع` | `onnx2torch.node_converters.sum.OnnxSum` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مجموع_ونكس_مجموع_ابلي_ريدوكتيون` | `onnx2torch.node_converters.sum.OnnxSum.apply_reduction` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مدى_ونكس_مدى` | `onnx2torch.node_converters.range.OnnxRange` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مدى_ونكس_مدى_فوروارد` | `onnx2torch.node_converters.range.OnnxRange.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مود_ونكس_مود` | `onnx2torch.node_converters.mod.OnnxMod` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_مود_ونكس_مود_فوروارد` | `onnx2torch.node_converters.mod.OnnxMod.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نمس_ونكس_نون_أقصى_سوبريسيون` | `onnx2torch.node_converters.nms.OnnxNonMaxSuppression` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نمس_ونكس_نون_أقصى_سوبريسيون_فوروارد` | `onnx2torch.node_converters.nms.OnnxNonMaxSuppression.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نونزيرو_ونكس_نون_زيرو` | `onnx2torch.node_converters.nonzero.OnnxNonZero` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نونزيرو_ونكس_نون_زيرو_فوروارد` | `onnx2torch.node_converters.nonzero.OnnxNonZero.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نيج_ونكس_نيج` | `onnx2torch.node_converters.neg.OnnxNeg` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_نيج_ونكس_نيج_فوروارد` | `onnx2torch.node_converters.neg.OnnxNeg.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ديناميك_اكسيس` | `onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeDynamicAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ديناميك_اكسيس_فوروارد` | `onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeDynamicAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ستاتيك_اكسيس` | `onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeStaticAxes` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ونسكويز_ونكس_ونسكويز_ستاتيك_اكسيس_فوروارد` | `onnx2torch.node_converters.unsqueeze.OnnxUnsqueezeStaticAxes.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_وهير_ونكس_وهير` | `onnx2torch.node_converters.where.OnnxWhere` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_وهير_ونكس_وهير_فوروارد` | `onnx2torch.node_converters.where.OnnxWhere.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ي_ليك_ونكس_ي_ليك` | `onnx2torch.node_converters.eye_like.OnnxEyeLike` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ي_ليك_ونكس_ي_ليك_فوروارد` | `onnx2torch.node_converters.eye_like.OnnxEyeLike.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يدينتيتي_ونكس_انسخ_يدينتيتي` | `onnx2torch.node_converters.identity.OnnxCopyIdentity` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يدينتيتي_ونكس_انسخ_يدينتيتي_فوروارد` | `onnx2torch.node_converters.identity.OnnxCopyIdentity.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يسنان_ونكس_هل_نا_N` | `onnx2torch.node_converters.isnan.OnnxIsNaN` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يسنان_ونكس_هل_نا_N_فوروارد` | `onnx2torch.node_converters.isnan.OnnxIsNaN.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يسينف_ونكس_هل_ينف` | `onnx2torch.node_converters.isinf.OnnxIsInf` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يسينف_ونكس_هل_ينف_فوروارد` | `onnx2torch.node_converters.isinf.OnnxIsInf.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يكسباند_ونكس_يكسباند` | `onnx2torch.node_converters.expand.OnnxExpand` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_يكسباند_ونكس_يكسباند_فوروارد` | `onnx2torch.node_converters.expand.OnnxExpand.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ينستانك_نورم_ونكس_ينستانك_نورم` | `onnx2torch.node_converters.instance_norm.OnnxInstanceNorm` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ينستانك_نورم_ونكس_ينستانك_نورم_فوروارد` | `onnx2torch.node_converters.instance_norm.OnnxInstanceNorm.forward` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ينسوم_ونكس_ينسوم` | `onnx2torch.node_converters.einsum.OnnxEinsum` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ينسوم_ونكس_ينسوم_فوروارد` | `onnx2torch.node_converters.einsum.OnnxEinsum.forward` | دالة |
| `ونكس_2_تورتش_وتيلس_بادينج_هل_متماثل_ونكس_بادينج` | `onnx2torch.utils.padding.is_symmetric_onnx_padding` | دالة |
| `ونكس_2_تورتش_وتيلس_بادينج_ونكس_اوتو_حشو_إلى_تورتش_بادينج` | `onnx2torch.utils.padding.onnx_auto_pad_to_torch_padding` | دالة |
| `ونكس_2_تورتش_وتيلس_دتيب_ونكس_دتيب_إلى_تورتش_دتيب` | `onnx2torch.utils.dtype.onnx_dtype_to_torch_dtype` | دالة |
| `ونكس_2_تورتش_وتيلس_دتيب_ونكس_دتيب_إلى_نومبي_دتيب` | `onnx2torch.utils.dtype.onnx_dtype_to_numpy_dtype` | دالة |
| `ونكس_2_تورتش_وتيلس_ساف_شاب_ينفيرينك_ساف_شاب_ينفيرينك` | `onnx2torch.utils.safe_shape_inference.safe_shape_inference` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_افتراضي_يكسبورت_إلى_ونكس` | `onnx2torch.utils.custom_export_to_onnx.DefaultExportToOnnx` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_افتراضي_يكسبورت_إلى_ونكس_سيمبوليك` | `onnx2torch.utils.custom_export_to_onnx.DefaultExportToOnnx.symbolic` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس` | `onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_باكوارد` | `onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.backward` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_سيمبوليك` | `onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.symbolic` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_فوروارد` | `onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.forward` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_كوستوم_يكسبورت_إلى_ونكس_يكسبورت` | `onnx2torch.utils.custom_export_to_onnx.CustomExportToOnnx.export` | دالة |
| `ونكس_2_تورتش_وتيلس_كوستوم_يكسبورت_إلى_ونكس_ونكس_إلى_تورتش_مودول_ويث_كوستوم_يكسبورت` | `onnx2torch.utils.custom_export_to_onnx.OnnxToTorchModuleWithCustomExport` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_جلب_شاب_فروم_قيمة_معلومات` | `onnx2torch.utils.common.get_shape_from_value_info` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_جلب_كونست_قيمة` | `onnx2torch.utils.common.get_const_value` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_جلب_ونكس_فيرسيون` | `onnx2torch.utils.common.get_onnx_version` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_وبيراتيون_كونفيرتير_نتيجة` | `onnx2torch.utils.common.OperationConverterResult` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_ولد_ستيل_برودكاست` | `onnx2torch.utils.common.old_style_broadcast` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_ونكس_إلى_تورتش_مودول` | `onnx2torch.utils.common.OnnxToTorchModule` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_ونكس_مابينج` | `onnx2torch.utils.common.OnnxMapping` | دالة |
| `ونكس_2_تورتش_وتيلس_كومون_ونكس_مابينج_فروم_نود` | `onnx2torch.utils.common.onnx_mapping_from_node` | دالة |
| `ونكس_2_تورتش_وتيلس_ينديسيس_وبكاست_ينديسيس` | `onnx2torch.utils.indices.upcast_indices` | دالة |
| `ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور` | `onnx2torch.onnx_tensor.OnnxTensor` | دالة |
| `ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_إلى_تورتش` | `onnx2torch.onnx_tensor.OnnxTensor.to_torch` | دالة |
| `ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_إلى_نومبي` | `onnx2torch.onnx_tensor.OnnxTensor.to_numpy` | دالة |
| `ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_فروم_تورتش` | `onnx2torch.onnx_tensor.OnnxTensor.from_torch` | دالة |
| `ونكس_2_تورتش_ونكس_تينسور_ونكس_تينسور_فروم_نومبي` | `onnx2torch.onnx_tensor.OnnxTensor.from_numpy` | دالة |
| `ونكس_2_تورتش_ونكس_جراف_قيمة_نوع` | `onnx2torch.onnx_graph.ValueType` | دالة |
| `ونكس_2_تورتش_ونكس_جراف_ونكس_جراف` | `onnx2torch.onnx_graph.OnnxGraph` | دالة |
| `ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_جينيرات_نود_اسم` | `onnx2torch.onnx_graph.OnnxGraph.generate_node_name` | دالة |
| `ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_قيمة_اس_نود_اوتبوت` | `onnx2torch.onnx_graph.OnnxGraph.value_as_node_output` | دالة |
| `ونكس_2_تورتش_ونكس_جراف_ونكس_جراف_قيمة_نوع` | `onnx2torch.onnx_graph.OnnxGraph.value_type` | دالة |
| `ونكس_2_تورتش_ونكس_نود_ونكس_نود` | `onnx2torch.onnx_node.OnnxNode` | دالة |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_AXIS` | `onnx2torch.node_converters.arg_extrema.DEFAULT_AXIS` | ثابت |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_سيليكت_LAST_INDEX` | `onnx2torch.node_converters.arg_extrema.DEFAULT_SELECT_LAST_INDEX` | ثابت |
| `ونكس_2_تورتش_نود_كونفيرتيرس_ارج_يكستريما_افتراضي_كيبديمس` | `onnx2torch.node_converters.arg_extrema.DEFAULT_KEEPDIMS` | ثابت |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_AXIS_افتراضي_VALUE` | `onnx2torch.node_converters.layer_norm.AXIS_DEFAULT_VALUE` | ثابت |
| `ونكس_2_تورتش_نود_كونفيرتيرس_لير_نورم_يبسيلون_افتراضي_VALUE` | `onnx2torch.node_converters.layer_norm.EPSILON_DEFAULT_VALUE` | ثابت |
