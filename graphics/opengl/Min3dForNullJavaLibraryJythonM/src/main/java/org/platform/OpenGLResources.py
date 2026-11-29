# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.platform

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLResources(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return OpenGLResources.instance
    

    def init(self):
        pass
    

    def isExcluded(self, name):
        raise RuntimeError()
    

    def getIdentifier(self, name, defType, defPackage):
        raise RuntimeError()
    

    # throws Exception
    def openRawResource(self, id):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    # throws Exception
    def openRawResourceFromName(self, resourceName):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    # throws Exception
    def getResourceAsStream(self, resourceName):
        from ab.java.io.InputStream import InputStream
        raise RuntimeError()
    

    def getPackageName(self):
        raise RuntimeError()
# from java.io.InputStream import InputStream


def _OpenGLResources_instance():
    return OpenGLResources()

lazy_static(OpenGLResources, "instance", _OpenGLResources_instance)

