# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals



class NullServiceReference(object):
    

    def getProperty(self, key):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_OBJECT
    

    def getPropertyKeys(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().getArrayInstance()
    

    def compareTo(self, o):
        raise RuntimeError()
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


