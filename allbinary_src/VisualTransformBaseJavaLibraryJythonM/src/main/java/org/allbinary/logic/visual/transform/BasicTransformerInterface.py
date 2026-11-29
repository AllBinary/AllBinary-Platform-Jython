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
# package org.allbinary.logic.visual.transform

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.visual.transform.info.CompositeTransformInfoInterface import CompositeTransformInfoInterface


# Java interface
@java_inherited_overloads
class BasicTransformerInterface(CompositeTransformInfoInterface):
    

    def setInputStream(self, inputStream):
        from ab.java.io.InputStream import InputStream
        raise NotImplementedError()
    

    def setURIResolver(self, uriResolver):
        raise NotImplementedError()
    

    def getStreamSource(self):
        raise NotImplementedError()
    

    def getInputStream(self):
        from ab.java.io.InputStream import InputStream
        raise NotImplementedError()
    

    def getURIResolver(self):
        raise NotImplementedError()
    

    # throws Exception
    def translate(self, xmlDocumentStr):
        raise NotImplementedError()
# from java.io.InputStream import InputStream
# from javax.xml.transform.URIResolver import URIResolver
# from javax.xml.transform.stream.StreamSource import StreamSource


