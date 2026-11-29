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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface


class CategoryRequestHelperFactory(TagHelperFactoryInterface):
    CLASSNAME = "admin.taghelpers.CategoryRequestHelper"
    FACTORYNAME = "CategoryRequestHelperFactory"
    

    def __init__(self):
        pass
    

    # throws LicensingException
    def getInstance(self, hashMap, pageContext):
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return HelperFactory.getInstance(CategoryRequestHelperFactory.FACTORYNAME, CategoryRequestHelperFactory.CLASSNAME, hashMap, pageContext)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException


