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
# package org.allbinary.business.user.modules.customer.affiliate

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.user.modules.User import User


@java_inherited_overloads
class AffiliateUser(User):
    def _java_defaults(self):
        vars(self).setdefault("affiliateSales", None)

    def _init_fields(self):
        if "affiliateSales" not in vars(self): self.affiliateSales = None

    def __init__(self, *args):
        if len(args) == 0:
            AffiliateUser._constructor0(self, *args)
        elif len(args) == 1:
            AffiliateUser._constructor1(self, *args)
    

    def _constructor0(self):
        AffiliateUser._java_defaults(self)
        from ab.org.allbinary.business.advertisement.affiliate.sales.AffiliateSales import AffiliateSales
        super(AffiliateUser, self).__init__()
        AffiliateUser._init_fields(self)
        self.affiliateSales = AffiliateSales()
    

    @java_hints(userHashMap="HashMap")
    def _constructor1(self, userHashMap):
        AffiliateUser._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.advertisement.affiliate.sales.AffiliateSales import AffiliateSales
        super(AffiliateUser, self).__init__(userHashMap)
        AffiliateUser._init_fields(self)
        self.affiliateSales = AffiliateSales()
    

    @java_hints(weblisketSession="WeblisketSessionInterface")
    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        java_super_call(super(AffiliateUser, self), "validateSession", weblisketSession)
        self.updateSession(weblisketSession)
    

    @java_hints(weblisketSession="WeblisketSessionInterface")
    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        weblisketSession.setStoreName(self.getPermissions())
    

    def isSessionValid(self):
        return java_predicate(self.affiliateSales, "isValid")
# from java.util.HashMap import HashMap
# from org.allbinary.business.advertisement.affiliate.sales.AffiliateSales import AffiliateSales
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


