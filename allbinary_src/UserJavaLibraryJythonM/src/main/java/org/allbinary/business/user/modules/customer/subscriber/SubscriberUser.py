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
# package org.allbinary.business.user.modules.customer.subscriber

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.business.user.modules.User import User


@java_inherited_overloads
class SubscriberUser(User):
    def _java_defaults(self):
        vars(self).setdefault("subscription", None)

    def _init_fields(self):
        if "subscription" not in vars(self): self.subscription = None

    def __init__(self, *args):
        if len(args) == 0:
            SubscriberUser._constructor0(self, *args)
        elif len(args) == 1:
            SubscriberUser._constructor1(self, *args)
    

    def _constructor0(self):
        SubscriberUser._java_defaults(self)
        from ab.org.allbinary.business.user.subscription.Subscription import Subscription
        super(SubscriberUser, self).__init__()
        SubscriberUser._init_fields(self)
        self.subscription = Subscription()
    

    def _constructor1(self, userHashMap):
        SubscriberUser._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.subscription.Subscription import Subscription
        super(SubscriberUser, self).__init__(userHashMap)
        SubscriberUser._init_fields(self)
        self.subscription = Subscription()
    

    def validateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        java_super_call(super(SubscriberUser, self), "validateSession", weblisketSession)
        self.updateSession(weblisketSession)
    

    def updateSession(self, weblisketSession):
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface
        weblisketSession.setStoreName(self.getPermissions())
    

    def isSessionValid(self):
        return java_predicate(self.subscription, "isSubscribed")
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.subscription.Subscription import Subscription
# from org.allbinary.logic.communication.http.request.session.WeblisketSessionInterface import WeblisketSessionInterface


