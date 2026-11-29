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
# package org.allbinary.data.tables.user.address

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class StreetAddressesEntityInterface(BasicDataTableInterface):
    

    def remove(self, index):
        raise NotImplementedError()
    

    def add(self, address):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def update(self, address):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def getLastId(self):
        raise NotImplementedError()
    

    def getDefault(self):
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        raise NotImplementedError()
    

    def setDefault(self, value):
        raise NotImplementedError()
# from org.allbinary.business.user.address.StreetAddress import StreetAddress


