# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.logic.communication.log.config.type

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogConfigTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.NO_DESCRIPTION = "No Description"
        self.AUTHENTICATION = LogConfigType("Authentication", self.NO_DESCRIPTION)
        self.AUTHENTICATIONERROR = LogConfigType("Authentication Error", self.NO_DESCRIPTION)
        self.CATEGORY = LogConfigType("Category", self.NO_DESCRIPTION)
        self.CATEGORYERROR = LogConfigType("Category Error", self.NO_DESCRIPTION)
        self.CRYPT = LogConfigType("Crypt", self.NO_DESCRIPTION)
        self.CRYPTERROR = LogConfigType("Crypt Error", self.NO_DESCRIPTION)
        self.EMAILLOGGING = LogConfigType("Email", self.NO_DESCRIPTION)
        self.EMAILLOGGINGERROR = LogConfigType("Email Error", self.NO_DESCRIPTION)
        self.ENTITYFACTORYERROR = LogConfigType("Entity Factory Error", self.NO_DESCRIPTION)
        self.NETBEANS_MODULE = LogConfigType("NetBeans Module", self.NO_DESCRIPTION)
        self.NETBEANS_MODULE_ERROR = LogConfigType("NetBeans Module Error", self.NO_DESCRIPTION)
        self.FACTORYERROR = LogConfigType("General Factory Error", self.NO_DESCRIPTION)
        self.FILE = LogConfigType("File", self.NO_DESCRIPTION)
        self.FILEERROR = LogConfigType("File Error", self.NO_DESCRIPTION)
        self.HTTP = LogConfigType("HTTP", self.NO_DESCRIPTION)
        self.HTTPERROR = LogConfigType("HTTP Error", self.NO_DESCRIPTION)
        self.HTTPREQUEST = LogConfigType("Http Request", self.NO_DESCRIPTION)
        self.HTTPREQUESTERROR = LogConfigType("Http Request Error", self.NO_DESCRIPTION)
        self.IDLOGGING = LogConfigType("ID Logging", self.NO_DESCRIPTION)
        self.JSPEXTRAOUTPUT = LogConfigType("JSP Extra Output", self.NO_DESCRIPTION)
        self.JSPTAGEXTRAOUTPUT = LogConfigType("JSP Tag Extra Output", self.NO_DESCRIPTION)
        self.JSPTAG = LogConfigType("JSP Tag", self.NO_DESCRIPTION)
        self.JSPTAGERROR = LogConfigType("JSP Tag Error", self.NO_DESCRIPTION)
        self.LICENSING = LogConfigType("Licensing", self.NO_DESCRIPTION)
        self.LICENSINGERROR = LogConfigType("Licensing Error", self.NO_DESCRIPTION)
        self.LOADER = LogConfigType("Loader", self.NO_DESCRIPTION)
        self.LOADERERROR = LogConfigType("Loader Error", self.NO_DESCRIPTION)
        self.OS = LogConfigType("OS", self.NO_DESCRIPTION)
        self.OSERROR = LogConfigType("OS Error", self.NO_DESCRIPTION)
        self.PAYMENT = LogConfigType("Payment", self.NO_DESCRIPTION)
        self.PAYMENTERROR = LogConfigType("Payment Error", self.NO_DESCRIPTION)
        self.PRELOADER = LogConfigType("PreLoader", self.NO_DESCRIPTION)
        self.PRELOADERERROR = LogConfigType("PreLoader Error", self.NO_DESCRIPTION)
        self.PRODUCTSEARCHLOGGING = LogConfigType("Product Search Logging", self.NO_DESCRIPTION)
        self.PRODUCTSEARCHLOGGINGERROR = LogConfigType("Product Search Logging Error", self.NO_DESCRIPTION)
        self.SERVLET = LogConfigType("Servlet", self.NO_DESCRIPTION)
        self.SERVLETERROR = LogConfigType("Servlet Error", self.NO_DESCRIPTION)
        self.SHIPPINGERROR = LogConfigType("Shipping Error", self.NO_DESCRIPTION)
        self.SQLLOGGINGERROR = LogConfigType("SQL Error", self.NO_DESCRIPTION)
        self.SQLLOGGING = LogConfigType("SQL Logging", self.NO_DESCRIPTION)
        self.SQLTAGS = LogConfigType("SQL Tag Logging", self.NO_DESCRIPTION)
        self.SQLTAGSERROR = LogConfigType("SQL Tag Error", self.NO_DESCRIPTION)
        self.STYLE = LogConfigType("Style", self.NO_DESCRIPTION)
        self.STYLEERROR = LogConfigType("Style Error", self.NO_DESCRIPTION)
        self.TAGHELPER = LogConfigType("Tag Helper", self.NO_DESCRIPTION)
        self.TAGHELPERERROR = LogConfigType("Tag Helper Error", self.NO_DESCRIPTION)
        self.TAGHELPERFACTORY = LogConfigType("Tag Helper Factory", self.NO_DESCRIPTION)
        self.TAGHELPERFACTORYERROR = LogConfigType("Tag Helper Factory Error", self.NO_DESCRIPTION)
        self.TAX = LogConfigType("Tax", self.NO_DESCRIPTION)
        self.TAXERROR = LogConfigType("Tax Error", self.NO_DESCRIPTION)
        self.VALIDATION = LogConfigType("Validation", self.NO_DESCRIPTION)
        self.VALIDATIONERROR = LogConfigType("Validation Error", self.NO_DESCRIPTION)
        self.VIEW = LogConfigType("View", self.NO_DESCRIPTION)
        self.VIEWERROR = LogConfigType("View Error", self.NO_DESCRIPTION)
        self.VIEWFACTORYERROR = LogConfigType("View Factory Error", self.NO_DESCRIPTION)
        self.WORKFLOW = LogConfigType("Workflow", self.NO_DESCRIPTION)
        self.WORKFLOWERROR = LogConfigType("Workflow Error", self.NO_DESCRIPTION)
        self.XMLLOGGING = LogConfigType("XML Logging", self.NO_DESCRIPTION)
        self.XMLLOGGINGERROR = LogConfigType("XML Logging Error", self.NO_DESCRIPTION)
        self.XSLLOGGING = LogConfigType("XSL Logging", self.NO_DESCRIPTION)
        self.XSLLOGGINGERROR = LogConfigType("XSL Logging Error", self.NO_DESCRIPTION)
        self.REPLACE = LogConfigType("Replace", self.NO_DESCRIPTION)
        self.REPLACE_INFO = LogConfigType("Replace Info", self.NO_DESCRIPTION)
        self.REPLACEERROR = LogConfigType("Replace Error", self.NO_DESCRIPTION)
        self.SQLLOGGINGPOOL = LogConfigType("SQL Pool", self.NO_DESCRIPTION)
        self.SQLLOGGINGPOOLERROR = LogConfigType("SQL Pool Error", self.NO_DESCRIPTION)
        self.STATICPAGEGENERATIONLOGGING = LogConfigType("Static Page Generation Logging", self.NO_DESCRIPTION)
        self.STATICPAGEGENERATIONLOGGINGERROR = LogConfigType("Static Page Generation Logging Error", self.NO_DESCRIPTION)
    

    @staticmethod
    def getInstance():
        return LogConfigTypeFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        LogConfigTypeFactory._init_fields(self)
        PreLogUtil.put("FreeBlisket", self, CommonStrings.getInstance().CONSTRUCTOR)
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType


def _LogConfigTypeFactory_instance():
    return LogConfigTypeFactory()

lazy_static(LogConfigTypeFactory, "instance", _LogConfigTypeFactory_instance)

