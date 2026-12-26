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
# package org.allbinary.globals

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class URLGLOBALS(object):
    urlGlobalsInterface = None
    

    @staticmethod
    @java_hints(urlGlobalsInterface="UrlGlobalsInterface")
    def init(urlGlobalsInterface):
        URLGLOBALS.urlGlobalsInterface = urlGlobalsInterface
    

    @staticmethod
    def isTestingMode():
        return java_predicate(URLGLOBALS.urlGlobalsInterface, "isTestingMode")
    

    @staticmethod
    def getWebappPath():
        return URLGLOBALS.urlGlobalsInterface.getWebappPath()
    

    @staticmethod
    def getTestHtmlPath():
        return URLGLOBALS.urlGlobalsInterface.getTestHtmlPath()
    

    # throws Exception
    @staticmethod
    def getMainPath():
        return URLGLOBALS.urlGlobalsInterface.getMainPath()


def _URLGLOBALS_urlGlobalsInterface():
    from ab.org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
    return AppUrlGlobals.NULL_APP_URL_GLOBALS

lazy_static(URLGLOBALS, "urlGlobalsInterface", _URLGLOBALS_urlGlobalsInterface)

