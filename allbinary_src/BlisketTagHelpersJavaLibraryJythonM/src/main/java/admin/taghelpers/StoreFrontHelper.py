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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.TagHelper import TagHelper


@java_inherited_overloads
class StoreFrontHelper(TagHelper):
    def _java_defaults(self):
        vars(self).setdefault("storeFrontInterface", None)
        vars(self).setdefault("currentLocation", None)
        vars(self).setdefault("currentHomeLocation", None)

    def _init_fields(self):
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "currentLocation" not in vars(self): self.currentLocation = None
        if "currentHomeLocation" not in vars(self): self.currentHomeLocation = None
    

    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def __init__(self, hashMap, pageContext):
        StoreFrontHelper._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        super(StoreFrontHelper, self).__init__()
        StoreFrontHelper._init_fields(self)
        storeName = hashMap.get(StoreFrontData.getInstance().NAME)
        if storeName is not None:
            self.storeFrontInterface = StoreFrontFactory.getInstance(storeName)
            self.currentLocation = Replace(CommonSeps.getInstance().SPACE, "%20").all((_js if [_js for _js in (self.storeFrontInterface.getCurrentHostName(),)][0] is not None else "null") + (_js if [_js for _js in (self.storeFrontInterface.getCurrentHostNamePath(),)][0] is not None else "null"))
            self.currentHomeLocation = Replace(CommonSeps.getInstance().SPACE, "%20").all((_js if [_js for _js in (self.storeFrontInterface.getCurrentHomeHostName(),)][0] is not None else "null") + (_js if [_js for _js in (self.storeFrontInterface.getCurrentHomeHostNamePath(),)][0] is not None else "null"))
        else:
            stringUtil = StringUtil.getInstance()
            self.storeFrontInterface = StoreFront()
            self.currentLocation = stringUtil.EMPTY_STRING
            self.currentHomeLocation = stringUtil.EMPTY_STRING
    

    def getCurrentLocation(self):
        return self.currentLocation
    

    def getCurrentHomeLocation(self):
        return self.currentHomeLocation
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFront import StoreFront
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.string.CommonSeps import CommonSeps


