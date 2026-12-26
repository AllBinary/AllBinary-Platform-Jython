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
# package views.compound

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.AbTransformer import AbTransformer


@java_inherited_overloads
class CompoundTransform(AbTransformer):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abeClientInformation", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        self.logUtil = LogUtil.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        CompoundTransform._java_defaults(self)
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
        from ab.org.allbinary.data.tree.dom.StoreUriResolver import StoreUriResolver
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.views.compound.objectConfig.CompoundContextTransformInfoObjectConfig import CompoundContextTransformInfoObjectConfig
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(CompoundTransform, self).__init__(transformInfoInterface)
        CompoundTransform._init_fields(self)
        self.setURIResolver(StoreUriResolver(self.getTransformInfoInterface(), self.getURIResolver()))
        objectConfig = CompoundContextTransformInfoObjectConfig(self.abeClientInformation, self.getTransformInfoInterface(), self.getTransformInfoInterface().getObjectConfigInterface().toXmlDoc())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("\nObjectConfig: \n" + (_js if [_js for _js in (unicode(objectConfig),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
        templateInputStream = objectConfig.createInputStream()
        self.setInputStream(templateInputStream)
# from java.io.InputStream import InputStream
# from javax.xml.transform.URIResolver import URIResolver
# from org.allbinary.data.tree.dom.BasicUriResolver import BasicUriResolver
# from org.allbinary.data.tree.dom.StoreUriResolver import StoreUriResolver
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from views.compound.objectConfig.CompoundContextTransformInfoObjectConfig import CompoundContextTransformInfoObjectConfig
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


