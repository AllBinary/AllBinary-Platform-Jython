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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class InitInfoInterface(object):
    

    def isTesting(self):
        raise NotImplementedError()
    

    def getTesting(self):
        raise NotImplementedError()
    

    def getTestHtmlPath(self):
        raise NotImplementedError()
    

    def getMainPath(self):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTesting(self, value):
        raise NotImplementedError()
    

    @java_hints(value="AbPath")
    def setTestHtmlPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    @java_hints(value="AbPath")
    def setMainPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(testing="str")
    def isTestingValid(self, testing):
        raise NotImplementedError()
    

    @java_hints(value="AbPath")
    def isTestHtmlPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    @java_hints(value="AbPath")
    def isMainPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
# from org.allbinary.logic.io.path.AbPath import AbPath


