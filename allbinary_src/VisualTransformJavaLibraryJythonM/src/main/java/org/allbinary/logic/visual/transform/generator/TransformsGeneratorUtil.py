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
# package org.allbinary.logic.visual.transform.generator

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransformsGeneratorUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return TransformsGeneratorUtil.instance
    

    def __init__(self):
        TransformsGeneratorUtil._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoInterface="TransformInfoInterface", group="str")
    def generateComponentsFromObjectConfig_j3(self, abeClientInformation, transformInfoInterface, group):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Started Group: " + (group if group is not None else "null"), self, "generateComponentsFromObjectConfig(2)")
        transformInfoObjectConfigInterface = transformInfoInterface.getObjectConfigInterface()
        result = self.generateComponentsFromObjectConfig(abeClientInformation, transformInfoObjectConfigInterface, transformInfoInterface, group)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("End Group: " + (group if group is not None else "null"), self, "generateComponentsFromObjectConfig(2)")
        return result
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", transformInfoObjectConfigInterface="TransformInfoObjectConfigInterface", transformInfoInterface="TransformInfoInterface", group="str")
    def generateComponentsFromObjectConfig_j4(self, abeClientInformation, transformInfoObjectConfigInterface, transformInfoInterface, group):
        from ab.org.allbinary.logic.visual.transform.generator.TransformGeneratorUtil import TransformGeneratorUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Started Group: " + (group if group is not None else "null"), self, "generateComponentsFromObjectConfig()")
        transformInfoObjectConfigComponentVector = transformInfoObjectConfigInterface.getTransformsGroup(group)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("Processing ")
            stringBuffer.appendint(transformInfoObjectConfigComponentVector.size())
            stringBuffer.append(" Components Group: ")
            stringBuffer.append(group)
            self.logUtil.putF(unicode(stringBuffer), self, "generateComponentsFromObjectConfig()")
        if transformInfoObjectConfigComponentVector.size() < 1:
            raise Exception("No Pages Generated For Template.")
        size = transformInfoObjectConfigComponentVector.size()
        for index in range(0, size):
            transformInfoObjectConfigComponent = transformInfoObjectConfigComponentVector.get(index)
            TransformGeneratorUtil.getInstance().generate(abeClientInformation, transformInfoObjectConfigComponent, transformInfoInterface)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Done Group: " + (group if group is not None else "null"), self, "generateComponentsFromObjectConfig()")
        stringBuffer = StringMaker()
        stringBuffer.append("<!-- Generated all template views successfully for View: ")
        stringBuffer.append(transformInfoInterface.getName())
        stringBuffer.append("-->")
        return unicode(stringBuffer)

    def generateComponentsFromObjectConfig(self, *args):
        implementation = TransformsGeneratorUtil.__dict__.get("generateComponentsFromObjectConfig_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformsGeneratorUtil)(*args)
        return super(TransformsGeneratorUtil, self).generateComponentsFromObjectConfig(*args)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoDomNode import TransformInfoDomNode
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigInterface import TransformInfoObjectConfigInterface
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _TransformsGeneratorUtil_instance():
    return TransformsGeneratorUtil()

lazy_static(TransformsGeneratorUtil, "instance", _TransformsGeneratorUtil_instance)

