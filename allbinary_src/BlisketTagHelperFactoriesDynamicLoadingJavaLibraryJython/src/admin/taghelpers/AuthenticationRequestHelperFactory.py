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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface


class AuthenticationRequestHelperFactory(TagHelperFactoryInterface):
    CLASSNAME = "admin.taghelpers.AuthenticationRequestHelper"
    FACTORYNAME = "AuthenticationRequestHelperFactory"
    

    def __init__(self):
        pass
    

    # throws LicensingException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def getInstance_j2_1(self, hashMap, pageContext):
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return HelperFactory.getInstance(AuthenticationRequestHelperFactory.FACTORYNAME, AuthenticationRequestHelperFactory.CLASSNAME, hashMap, pageContext)
    

    # throws LicensingException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(hashMap="HashMap", httpServletRequest="HttpServletRequest")
    def getInstance_j2_2(self, hashMap, httpServletRequest):
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return HelperFactory.getInstance(AuthenticationRequestHelperFactory.FACTORYNAME, AuthenticationRequestHelperFactory.CLASSNAME, hashMap, httpServletRequest)

    def getInstance(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "HashMap" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "PageContext" for base in type(args[1]).__mro__)):
            return AuthenticationRequestHelperFactory.__dict__["getInstance_j2_1"].__get__(self, AuthenticationRequestHelperFactory)(*args)
        if len(args) == 2:
            return AuthenticationRequestHelperFactory.__dict__["getInstance_j2_2"].__get__(self, AuthenticationRequestHelperFactory)(*args)
        implementation = AuthenticationRequestHelperFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AuthenticationRequestHelperFactory)(*args)
        return super(AuthenticationRequestHelperFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from javax.servlet.http.HttpServletRequest import HttpServletRequest


