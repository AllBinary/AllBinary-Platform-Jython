# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.device

from __future__ import absolute_import, division, print_function, unicode_literals



class OpenGLESGraphicsFactory(object):
    

    def getOpenGLESGraphicsInstance(self):
        from ab.org.allbinary.device.OpenGLESNullGraphicsFactory import OpenGLESNullGraphicsFactory
        return OpenGLESNullGraphicsFactory.getInstance()


