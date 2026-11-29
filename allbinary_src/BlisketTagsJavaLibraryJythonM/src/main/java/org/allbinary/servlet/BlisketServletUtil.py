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
# package org.allbinary.servlet

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BlisketServletUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return BlisketServletUtil.instance
    

    def init(self, request):
        from ab.org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo
        urlGlobals = AppUrlGlobals()
        urlGlobals.setWebappPath(request.getServletContext().getRealPath(AbPathData.getInstance().SEPARATOR))
        URLGLOBALS.init(urlGlobals)
        WebappClassLoaderInfo.setLoader(__import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader())
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo


def _BlisketServletUtil_instance():
    return BlisketServletUtil()

lazy_static(BlisketServletUtil, "instance", _BlisketServletUtil_instance)

