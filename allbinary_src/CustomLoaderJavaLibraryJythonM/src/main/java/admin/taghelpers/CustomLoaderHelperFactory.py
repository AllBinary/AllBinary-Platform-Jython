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


class CustomLoaderHelperFactory(TagHelperFactoryInterface):
    CLASSNAME = "admin.taghelpers.CustomLoaderHelper"
    FACTORYNAME = "CustomLoaderHelperFactory"
    

    def __init__(self):
        pass
    

    # throws LicensingException
    @java_hints(hashMap="HashMap", pageContext="PageContext")
    def getInstance_j2(self, hashMap, pageContext):
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory
        abeClientInformation = ServiceClientInformationInterfaceFactory.getInstance()
        return getattr(HelperFactory, "getInstance_j5_2", HelperFactory.getInstance)(abeClientInformation, CustomLoaderHelperFactory.FACTORYNAME, CustomLoaderHelperFactory.CLASSNAME, hashMap, pageContext)
    

    # throws LicensingException
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getInstance_j1(self, abeClientInformation):
        from ab.admin.taghelpers.HelperFactory import HelperFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return HelperFactory.getInstance(abeClientInformation, CustomLoaderHelperFactory.FACTORYNAME, CustomLoaderHelperFactory.CLASSNAME)

    def getInstance(self, *args):
        implementation = CustomLoaderHelperFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, CustomLoaderHelperFactory)(*args)
        return super(CustomLoaderHelperFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from org.allbinary.logic.system.security.licensing.ServiceClientInformationInterfaceFactory import ServiceClientInformationInterfaceFactory


