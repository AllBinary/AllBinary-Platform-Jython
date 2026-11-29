# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.apache.xmlrpc

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads


@java_inherited_overloads
class XmlRpcException(Exception):
    

    def __init__(self, code, message):
        super(XmlRpcException, self).__init__(message)


