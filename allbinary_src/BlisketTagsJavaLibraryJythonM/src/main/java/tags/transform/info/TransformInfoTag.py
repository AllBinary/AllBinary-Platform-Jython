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
# package tags.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.ModifyTag import ModifyTag


@java_inherited_overloads
class TransformInfoTag(ModifyTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("storeName", None)
        vars(self).setdefault("objectFile", None)
        vars(self).setdefault("anyType", None)
        vars(self).setdefault("objectConfigFile", None)
        vars(self).setdefault("objectConfig", None)
        vars(self).setdefault("templateFile", None)
        vars(self).setdefault("template", None)
        vars(self).setdefault("dataFile", None)
        vars(self).setdefault("data", None)
        vars(self).setdefault("type_", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "name" not in vars(self): self.name = None
        if "storeName" not in vars(self): self.storeName = None
        if "objectFile" not in vars(self): self.objectFile = None
        if "anyType" not in vars(self): self.anyType = None
        if "objectConfigFile" not in vars(self): self.objectConfigFile = None
        if "objectConfig" not in vars(self): self.objectConfig = None
        if "templateFile" not in vars(self): self.templateFile = None
        if "template" not in vars(self): self.template = None
        if "dataFile" not in vars(self): self.dataFile = None
        if "data" not in vars(self): self.data = None
        if "type_" not in vars(self): self.type_ = None

    def __init__(self, *args):
        if len(args) == 0:
            TransformInfoTag._constructor0(self, *args)
        elif len(args) == 1:
            TransformInfoTag._constructor1(self, *args)
    

    def _constructor0(self):
        TransformInfoTag._java_defaults(self)
        from ab.taghelpers.transform.info.TransformInfoRequestHelperFactory import TransformInfoRequestHelperFactory
        super(TransformInfoTag, self).__init__(TransformInfoRequestHelperFactory())
        TransformInfoTag._init_fields(self)
    

    @java_hints(tagHelperFactoryInterface="TagHelperFactoryInterface")
    def _constructor1(self, tagHelperFactoryInterface):
        TransformInfoTag._java_defaults(self)
        from ab.admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface
        super(TransformInfoTag, self).__init__(tagHelperFactoryInterface)
        TransformInfoTag._init_fields(self)
    

    @java_hints(value="str")
    def setName(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.name = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().NAME, self.name)
    

    @java_hints(value="str")
    def setStoreName(self, value):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        self.storeName = value
        self.getPropertiesHashMap().put(StoreFrontData.getInstance().NAME, self.storeName)
    

    @java_hints(value="str")
    def setObjectFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.objectFile = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().OBJECTFILENAME, self.objectFile)
    

    @java_hints(value="str")
    def setObject(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.anyType = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().OBJECT, self.anyType)
    

    @java_hints(value="str")
    def setTemplateFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.templateFile = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().TEMPLATEFILENAME, self.templateFile)
    

    @java_hints(value="str")
    def setTemplate(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.template = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().TEMPLATE, self.template)
    

    @java_hints(value="str")
    def setDataFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.dataFile = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().DATAFILENAME, self.dataFile)
    

    @java_hints(value="str")
    def setData(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.data = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().DATA, self.data)
    

    @java_hints(value="str")
    def setObjectConfigFile(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.objectConfigFile = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().OBJECTCONFIGFILENAME, self.objectConfigFile)
    

    @java_hints(value="str")
    def setObjectConfig(self, value):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
        self.objectConfig = value
        self.getPropertiesHashMap().put(TransformInfoData.getInstance().OBJECTCONFIG, self.objectConfig)
    

    @java_hints(value="str")
    def setType(self, value):
        from ab.org.allbinary.logic.io.OutputTypeData import OutputTypeData
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.type_ = value
        self.getPropertiesHashMap().put(OutputTypeData.getInstance().NAME, self.type_)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
            self.logUtil.putF("TransformInfoTag type set: " + (self.type_ if self.type_ is not None else "null"), self, "setType")
    

    def getName(self):
        return self.name
    

    def getObjectFile(self):
        return self.objectFile
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        try:
            return java_super_call(super(TransformInfoTag, self), "doStartTag")
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from javax.servlet.jsp.JspTagException import JspTagException
# from admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.OutputTypeData import OutputTypeData
# from org.allbinary.logic.visual.transform.info.TransformInfoData import TransformInfoData
# from taghelpers.transform.info.TransformInfoRequestHelperFactory import TransformInfoRequestHelperFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


