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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PlatformKeyFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PlatformKeyFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            PlatformKeyFactory.instance = PlatformKeyFactory()
        return PlatformKeyFactory.instance
    

    def getString(self, keyCode):
        from ab.org.allbinary.game.input.PCGameKey import PCGameKey
        return PCGameKey.getString(keyCode)
    

    def isSubmission(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isSubmission(input)
    

    def isDelete(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isDelete(input)
    

    def isBackSpace(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isBackSpace(input)
    

    def isUp(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isUp(input)
    

    def isDown(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isDown(input)
    

    def isEnter(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isEnter(input)
    

    def isLeft(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isLeft(input)
    

    def isRight(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        return PCKeyFactory.getInstance().isRight(input)
# from org.allbinary.logic.NullUtil import NullUtil


def _PlatformKeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PlatformKeyFactory, "instance", _PlatformKeyFactory_instance)

