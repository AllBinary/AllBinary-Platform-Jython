# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package views.business.context.modules.storefront.generator

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.views.business.context.modules.storefront.generator.GeneratorStoreFrontContextView import GeneratorStoreFrontContextView


@java_inherited_overloads
class PreviewGeneratorStoreFrontContextView(GeneratorStoreFrontContextView):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        PreviewGeneratorStoreFrontContextView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(PreviewGeneratorStoreFrontContextView, self).__init__(transformInfoInterface)
        PreviewGeneratorStoreFrontContextView._init_fields(self)
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            httpTransformInfoInterface = self.getTransformInfoInterface()
            httpTransformInfoInterface.getPropertiesHashMap().put(TransformInfoData.getInstance().PARTIAL, (_js if [_js for _js in (CommonSeps.getInstance().SPACE,)][0] is not None else "null") + (_js if [_js for _js in (TransformInfosData.getInstance().PREVIEW,)][0] is not None else "null"))
            return self.view(TransformInfosData.getInstance().PREVIEW)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    _declared_view = view
    def view(self, *args, **kwargs):
        if len(args) + len(kwargs) == 0 and (kwargs or (True)): return PreviewGeneratorStoreFrontContextView._declared_view(self, *args, **kwargs)
        return super(PreviewGeneratorStoreFrontContextView, self).view(*args, **kwargs)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


