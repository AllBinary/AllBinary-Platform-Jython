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
# package org.allbinary.logic.control.validate

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class ValidatorBaseInterface(object):
    

    def isValid(self):
        raise NotImplementedError()
    

    def validationInfo(self):
        raise NotImplementedError()
    

    def toHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise NotImplementedError()
    

    def toList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


