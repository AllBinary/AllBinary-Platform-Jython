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
# package workflows.template.data

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.logic.control.workflow.WorkFlowInterface import WorkFlowInterface


class BasicWorkFlow(WorkFlowInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        if "validationDomNodeInterface" not in vars(self): self.validationDomNodeInterface = None
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
        if "pageContext" not in vars(self): self.pageContext = None
    

    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def __init__(self, propertiesHashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
        from ab.org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        BasicWorkFlow._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().WORKFLOW):
            self.logUtil.putF("Properties: " + (_js if [_js for _js in (unicode(propertiesHashMap),)][0] is not None else "null"), self, "BasicWorkFlow()")
        self.propertiesHashMap = propertiesHashMap
        self.pageContext = pageContext
        self.validationDomNodeInterface = TransformFactory.getInstance().getInstance(self.abeClientInformation, propertiesHashMap, pageContext)
    

    # throws Exception
    def getName(self):
        from ab.org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
        return self.getPropertiesHashMap().get(WorkFlowData.getInstance().NAME)
    

    def getPropertiesHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.propertiesHashMap
    

    def getPageContext(self):
        return self.pageContext
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().WORKFLOW):
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.PROCESS)
        if java_predicate(self.validationDomNodeInterface, "isValid"):
            self.pageContext.getOut().print_(self.validationDomNodeInterface.view())
            return int(TagSupport.EVAL_BODY_INCLUDE)
        else:
            self.pageContext.getOut().print_(self.validationDomNodeInterface.validationInfo())
            return int(TagSupport.SKIP_BODY)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from javax.servlet.jsp.tagext.TagSupport import TagSupport
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
# from org.allbinary.logic.control.workflow.WorkFlowData import WorkFlowData
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
# from org.allbinary.logic.visual.transform.TransformFactory import TransformFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


