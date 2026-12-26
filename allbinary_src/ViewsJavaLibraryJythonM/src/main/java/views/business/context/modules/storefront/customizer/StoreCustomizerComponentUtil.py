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
# package views.business.context.modules.storefront.customizer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class StoreCustomizerComponentUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return StoreCustomizerComponentUtil.instance
    

    def __init__(self):
        StoreCustomizerComponentUtil._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface")
    def generate_j2(self, abeClientInformation, transformInfoInterface):
        from ab.views.business.context.modules.storefront.customizer.CustomizerUtil import CustomizerUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Generating Modified Views For: " + (_js if [_js for _js in (transformInfoInterface.getName(),)][0] is not None else "null"), self, "generateModifiedViews()")
        customizerUtil = CustomizerUtil.getInstance()
        allCustomizedViews = customizerUtil.getTransformInfoObjectConfigGroupComponentNodes(transformInfoInterface)
        size = allCustomizedViews.size()
        for index in range(0, size):
            nextTransformInfoInterface = allCustomizedViews.get(index)
            allViewsToBeModified = customizerUtil.getTransformInfoObjectConfigComponentNodesToCustomize(transformInfoInterface, nextTransformInfoInterface)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("View or component that was modified by a Customizer: " + (_js if [_js for _js in (nextTransformInfoInterface.getName(),)][0] is not None else "null"), self, "generateModifiedViews()")
            self.generate(abeClientInformation, transformInfoInterface, allViewsToBeModified)
        return StringUtil.getInstance().EMPTY_STRING
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", allViewsToBeModifiedVector="BasicArrayList")
    def generate_j3(self, abeClientInformation, transformInfoInterface, allViewsToBeModifiedVector):
        from ab.views.business.context.modules.storefront.customizer.CustomizerUtil import CustomizerUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.generator.TransformGeneratorUtil import TransformGeneratorUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        customizerUtil = CustomizerUtil.getInstance()
        size = allViewsToBeModifiedVector.size()
        for index in range(0, size):
            nextTransformInfoInterface = allViewsToBeModifiedVector.get(index)
            specifiedTransformInfoInterface = customizerUtil.getTransformInfoInterfaceToCustomize(transformInfoInterface, nextTransformInfoInterface)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Retrieved: " + (_js if [_js for _js in (specifiedTransformInfoInterface.getName(),)][0] is not None else "null"), self, "generateModifiedViews()")
            TransformGeneratorUtil.getInstance().generate(abeClientInformation, nextTransformInfoInterface, specifiedTransformInfoInterface)

    def generate(self, *args):
        implementation = StoreCustomizerComponentUtil.__dict__.get("generate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StoreCustomizerComponentUtil)(*args)
        return super(StoreCustomizerComponentUtil, self).generate(*args)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.generator.TransformGeneratorUtil import TransformGeneratorUtil
# from org.allbinary.logic.visual.transform.info.TransformInfo import TransformInfo
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _StoreCustomizerComponentUtil_instance():
    return StoreCustomizerComponentUtil()

lazy_static(StoreCustomizerComponentUtil, "instance", _StoreCustomizerComponentUtil_instance)

