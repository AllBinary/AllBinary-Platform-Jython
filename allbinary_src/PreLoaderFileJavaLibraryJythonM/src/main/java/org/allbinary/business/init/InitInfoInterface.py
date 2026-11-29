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
    

    def setTesting(self, value):
        raise NotImplementedError()
    

    def setTestHtmlPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    def setMainPath(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    # throws Exception
    def isTestingValid(self, testing):
        raise NotImplementedError()
    

    def isTestHtmlPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
    

    def isMainPathValid(self, value):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        raise NotImplementedError()
# from org.allbinary.logic.io.path.AbPath import AbPath


