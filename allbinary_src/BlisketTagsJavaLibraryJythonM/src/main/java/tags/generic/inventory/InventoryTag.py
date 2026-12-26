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
# package tags.generic.inventory

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.StoreValidationTransformTag import StoreValidationTransformTag


@java_inherited_overloads
class InventoryTag(StoreValidationTransformTag):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        InventoryTag._java_defaults(self)
        super(InventoryTag, self).__init__()
        InventoryTag._init_fields(self)
    

    # throws LicensingException
    def search(self):
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.taghelpers.InventoryHelperFactory import InventoryHelperFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = InventoryHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            addressHelperClass = type(anyType)
            method = addressHelperClass.getMethod("search", None)
            result = method.invoke(anyType, None)
            self.pageContext.getOut().print_(result)
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to search Inventory by keyword"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "search()", e)
            try:
                self.pageContext.getOut().print_((error if error is not None else "null") + "<br>")
                self.pageContext.getOut().print_("Exception: " + java_str(e) + "<br>")
            except Exception as e2:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LICENSINGERROR):
                    self.logUtil.put("Exception in Exception Handling", self, "search()", e)
    

    # throws LicensingException
    def viewSummary(self):
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.taghelpers.InventoryHelperFactory import InventoryHelperFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            anyType = InventoryHelperFactory().getInstance(self.getPropertiesHashMap(), self.pageContext)
            helperClass = type(anyType)
            method = helperClass.getMethod("viewSummary", None)
            result = method.invoke(anyType, None)
            self.pageContext.getOut().print_(result)
        except LicensingException as e:
            raise e
        except Exception as e:
            error = "Failed to View Summary"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "viewSummary()", e)
            try:
                self.pageContext.getOut().print_((error if error is not None else "null") + "<br>")
                self.pageContext.getOut().print_("Exception: " + java_str(e) + "<br>")
            except Exception as e2:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().LICENSINGERROR):
                    self.logUtil.put("Exception in Exception Handling", self, "viewSummary())", e)
    

    # throws JspTagException
    def doStartTag(self):
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        try:
            if self.getCommand() is not None:
                if java_compare_to(self.getCommand(), GLOBALS2.SEARCH) == 0:
                    self.setName("Basic Search Inventory View")
                    self.setObjectFile("views.generic.inventory.AutoSearchValidationInventoryView")
                    self.search()
                    return self.EVAL_BODY_INCLUDE
                elif java_compare_to(self.getCommand(), GLOBALS2.VIEWSUMMARY) == 0:
                    self.setName("Basic Inventory View")
                    self.setObjectFile("views.generic.inventory.AutoValidationInventoryView")
                    self.viewSummary()
                    return self.EVAL_BODY_INCLUDE
                elif java_compare_to(self.getCommand(), GLOBALS2.VIEW) == 0:
                    self.setName("Basic Inventory View")
                    self.setObjectFile("views.generic.inventory.AutoValidationInventoryView")
                    return java_super_call(super(InventoryTag, self), "doStartTag")
                else:
                    raise Exception("No Such View Command: " + (_js if [_js for _js in (self.getCommand(),)][0] is not None else "null"))
            raise Exception("Command Null")
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return self.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return self.SKIP_BODY
# from java.lang.reflect.Method import Method
# from javax.servlet.jsp.JspTagException import JspTagException
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from taghelpers.InventoryHelperFactory import InventoryHelperFactory
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


