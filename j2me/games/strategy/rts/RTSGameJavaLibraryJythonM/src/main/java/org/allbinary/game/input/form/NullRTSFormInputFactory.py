# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.input.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullRTSFormInputFactory(object):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NullRTSFormInputFactory.SINGLETON
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory


def _NullRTSFormInputFactory_SINGLETON():
    from ab.org.allbinary.game.input.form.RTSFormInput import RTSFormInput
    from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
    return RTSFormInput(BasicGroupFactory.getInstance().NONE_ARRAY)

lazy_static(NullRTSFormInputFactory, "SINGLETON", _NullRTSFormInputFactory_SINGLETON)

