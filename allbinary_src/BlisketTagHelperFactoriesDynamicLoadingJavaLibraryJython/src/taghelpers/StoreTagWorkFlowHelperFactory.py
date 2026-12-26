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
# package taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface


class StoreTagWorkFlowHelperFactory(TagHelperFactoryInterface):
    CLASSNAME = "taghelpers.StoreTagWorkFlowHelper"
    FACTORYNAME = "taghelpers.StoreTagWorkFlowHelperFactory"
    

    def __init__(self):
        pass
    

    # throws Exception, LicensingException
    @java_hints(propertiesHashMap="HashMap", pageContext="PageContext")
    def getInstance(self, propertiesHashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return HelperFactory.getInstance(StoreTagWorkFlowHelperFactory.FACTORYNAME, StoreTagWorkFlowHelperFactory.CLASSNAME, propertiesHashMap, pageContext)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from admin.taghelpers.HelperFactory import HelperFactory
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


