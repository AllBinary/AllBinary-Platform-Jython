# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.apache.xmlrpc

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.apache.xmlrpc.XmlRpcHandler import XmlRpcHandler


class XmlRpcClient(XmlRpcHandler):

    def _init_fields(self):
        if "url" not in vars(self): self.url = None
    

    @java_hints(url="str")
    def __init__(self, url):
        from ab.java.net.MalformedURLException import MalformedURLException
        from ab.java.net.URL import URL
        XmlRpcClient._init_fields(self)
        self.url = URL(url)
    

    def getURL(self):
        from ab.java.net.URL import URL
        return self.url
    

    @java_hints(user="str", password="str")
    def setBasicAuthentication(self, user, password):
        pass
    

    # throws XmlRpcException, IOException
    @java_hints(method="str", params="BasicArrayList")
    def execute(self, method, params):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_OBJECT
    

    # throws XmlRpcException, IOException
    @java_hints(method="str", params="BasicArrayList", cryptInterface="CryptInterface")
    def executeWithCrypt(self, method, params, cryptInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return NullUtil.getInstance().NULL_OBJECT
# from java.io.IOException import IOException
# from java.net.MalformedURLException import MalformedURLException
# from java.net.URL import URL
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.init.crypt.jcehelper.CryptInterface import CryptInterface
# from org.allbinary.logic.NullUtil import NullUtil


