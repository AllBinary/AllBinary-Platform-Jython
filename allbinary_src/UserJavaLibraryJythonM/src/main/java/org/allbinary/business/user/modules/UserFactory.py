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
# package org.allbinary.business.user.modules

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.user.UserFactoryInterface import UserFactoryInterface


class UserFactory(UserFactoryInterface):
    

    def __init__(self):
        pass
    

    # throws Exception
    def getInstance(self, hashMap):
        from ab.org.allbinary.business.user.modules.User import User
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.UserInterface import UserInterface
        return User(hashMap)
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.UserInterface import UserInterface


