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
# package tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.tags.TransformTag import TransformTag


@java_inherited_overloads
class ValidationTransformTag(TransformTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("xslFile", None)
        vars(self).setdefault("logic", False)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "xslFile" not in vars(self): self.xslFile = None
        if "logic" not in vars(self): self.logic = False
    

    def __init__(self):
        ValidationTransformTag._java_defaults(self)
        from ab.taghelpers.ValidatedViewHelperFactory import ValidatedViewHelperFactory
        super(ValidationTransformTag, self).__init__(ValidatedViewHelperFactory())
        ValidationTransformTag._init_fields(self)
        self.logic = True
    

    @java_hints(value="str")
    def setXsl(self, value):
        self.xslFile = value
        self.setTemplateFile(self.xslFile)
    

    @java_hints(logic="bool")
    def setLogic(self, logic):
        self.logic = logic
    

    # throws Exception
    def isValid(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            helperClass = type(self.getHelper())
            method = helperClass.getMethod(self.commonStrings.IS_VALID, None)
            result = method.invoke(self.getHelper(), None)
            return result
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.IS_VALID, e)
            raise e
    

    # throws Exception
    def validationInfo(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            addressHelperClass = type(self.getHelper())
            method = addressHelperClass.getMethod("validationInfo", None)
            result = method.invoke(self.getHelper(), None)
            return result
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "validationInfo()", e)
            raise e
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                stringBuffer = StringMaker()
                request = self.pageContext.getRequest()
                stringBuffer.append("ValidationViewTag Start For: ")
                stringBuffer.append(self.getName())
                stringBuffer.append("\nView FIle: ")
                stringBuffer.append(self.getObjectFile())
                stringBuffer.append("\nRequest URI: ")
                stringBuffer.append(request.getRequestURI())
                self.logUtil.putF(unicode(stringBuffer), self, self.tagStrings.DO_START_TAG)
            self.setHelper()
            if java_predicate(self, "isValid"):
                java_super_call(super(ValidationTransformTag, self), "doStartTag")
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                    stringBuffer = StringMaker()
                    stringBuffer.append("View File: ")
                    stringBuffer.append(self.getObjectFile())
                    stringBuffer.append("\nLogic includes body if true=")
                    stringBuffer.appendboolean(self.logic)
                    self.logUtil.putF(unicode(stringBuffer), self, self.tagStrings.DO_START_TAG)
                if self.logic:
                    return self.EVAL_BODY_INCLUDE
                else:
                    return self.SKIP_BODY
            else:
                self.pageContext.getOut().print_(self.validationInfo())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
                    stringBuffer = StringMaker()
                    stringBuffer.append("View File: ")
                    stringBuffer.append(self.getObjectFile())
                    stringBuffer.append("\nisValid()=false")
                    stringBuffer.append("\nLogic skips body if true=")
                    stringBuffer.appendboolean(self.logic)
                    self.logUtil.putF(unicode(stringBuffer), self, self.tagStrings.DO_START_TAG)
                if self.logic:
                    return self.SKIP_BODY
                else:
                    return self.EVAL_BODY_INCLUDE
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
    

    def doEndTag(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().JSPTAG):
            self.logUtil.putF("Tag Ended", self, "doEndTag")
        self.logic = True
        return java_super_call(super(ValidationTransformTag, self), "doEndTag")
# from java.lang.reflect.Method import Method
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from taghelpers.ValidatedViewHelperFactory import ValidatedViewHelperFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


