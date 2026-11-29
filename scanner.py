import socket
import time
import sys
import argparse
import random
from concurrent.futures import ThreadPoolExecutor, as_completed


SPINNER = "|/-\\"

def scan_port(target_ip, port, results, args):
	
		sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		sock.settimeout(0.5)
		
		try:
			status = sock.connect_ex((target_ip, port))
			if args.verbose >= 3:
				print(f"Port {port} return status {status}")
			if status == 0:
				try:
					service = socket.getservbyport(port)
					
				except OSError:
					service = "Unknown"
				
				banner = grab_banner(target_ip, port)
				results.append({"port": port, "service": service, "banner": banner})
				print(f"\n[+] {port:<5} OPEN {service}")
				return True
			return False
			
		finally:
			sock.close()
			
	
	
	
def show_progress(current, total):
	spinner = SPINNER[current % len(SPINNER)]
	percent = (current / total) * 100
	bar_length = 20
	filled = int(bar_length * current / total)
	bar = "#" * filled + "-" * (bar_length - filled)
	print(f"\r{spinner} Scanning [{bar}] {percent:6.2f}% ({current}/{total})",
	end="",
	flush=True
	)
	

def grab_banner(target_ip, port):
	sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	sock.settimeout(2)
	
	try:
		sock.connect((target_ip, port))
		if port in [80, 8000, 8080]:
			request = (
			"HEAD / HTTP/1.1\r\n"
			f"Host: {target_ip}\r\n"
			"Connection: close\r\n\r\n"
			)
			sock.sendall(request.encode())
		banner = sock.recv(1024)
		banner = banner.decode(errors="ignore")
		for line in banner.splitlines():
			if line.lower().startswith("server:"):
				return line
		return "HTTP Service"
	except (socket.timeout, ConnectionRefusedError, OSError):
		return "No Banner"
	finally:
		sock.close()
	


def main():
	parser = argparse.ArgumentParser( description = "TCP Port Scanner")
	parser.add_argument("-t", "--target", help="Target IP or Domain", required = True)
	
	group = parser.add_mutually_exclusive_group()
	group.add_argument(
		"--common", 
		action = "store_true", 
		help="Scan common ports (1-1024)"
		)
	group.add_argument(
		"--all", 
		action = "store_true", 
		help="Scan all 65535 ports"
		)
	group.add_argument(
		"--custom", 
		nargs=2, 
		type=int, 
		metavar=("START", "END"), 
		help="Custom port range"
		)
	
	parser.add_argument(
		"-o", 
		"--output", 
		help="Save results to file")
	
	parser.add_argument(
		"-v",
		"--verbose", 
		action = "count", 
		default=0,
		help="Increase verbosity (-v, -vv, -vvv)"
		)
	parser.add_argument(
		"--stealth", 
		action = "store_true", 
		help="Enable stealth mode (slower scan)"
		)
	args = parser.parse_args()
	
	target = args.target
	
	print()
	print()
	print()
	print("   ||=== === ===        === === ===       === === ===            //\\\\            ||===         ||")
	print("   ||           ||    ||           ||   ||                      //  \\\\           ||  \\\\        ||")
	print("   ||           ||    ||                ||                     //    \\\\          ||   \\\\       ||")
	print("   ||           ||    ||                ||                    //      \\\\         ||    \\\\      ||")
	print("   ||=== === ===        === === ===     ||                   //        \\\\        ||     \\\\     ||")
	print("   ||                              ||   ||                  //==========\\\\       ||      \\\\    ||")
	print("   ||                              ||   ||                 //            \\\\      ||       \\\\   ||")
	print("   ||                 ||           ||   ||                //              \\\\     ||        \\\\  ||")
	print("   ||                   === === ===       === === ===    //                \\\\    ||         ===||")
	print()
	print()
	print()
	
	
	if args.custom:
		start_port, end_port = args.custom
		if start_port < 1 or end_port > 65535:
			parser.error("Port numbers must be between 1 and 65535.")
		if start_port > end_port:
			parser.error("START port must be less than or equal to END port.")
			
	elif args.all:
		start_port = 1
		end_port = 65535
	else:
		start_port = 1
		end_port = 1024
		
	if args.verbose >= 1:	
		print(f"\nScanning {target}...\n")
	found_open = False
	open_port_count = 0
	
	try:
		target_ip = socket.gethostbyname(target)
		if args.verbose >= 1:	
			print(f"Resolved IP: {target_ip}")
	except socket.gaierror:
		print("Invalid IP Address or Domain")
		sys.exit()
	
	print()
	print()
	start_time = time.time() 
	
	completed = 0
	results = []
	futures = []
	total_ports = end_port - start_port +1
	try: 
		with ThreadPoolExecutor(max_workers=100) as executor:
			for port in range(start_port,end_port +1):
				future = executor.submit(scan_port, target_ip, port, results, args)
				futures.append(future)
				
				if args.stealth:
					time.sleep(random.uniform(0.1, 0.4))
			
				if args.verbose >= 2:
					print(f"\rScanning Port {port}", 
					end="",
					flush=True)
				
			
				
			print()
			
		
		for future in as_completed(futures):
			completed += 1
			if future.result():
				found_open = True
				open_port_count+=1
			if args.verbose<2:
				show_progress(completed, total_ports)
	except OSError as e:
		print(f"\n Scan aborted: {e}")
		return
		
	end_time = time.time()
	scan_time = end_time - start_time
	
	print()		
	print()
	print("+===========+")
	print("|SCAN REPORT|")
	print("+===========+")
	
	
	
	print(f" Target            : {target_ip}")
	print(f" Port Range        : {start_port} - {end_port}")
	print()
	print()
	print("PORT        STATE       SERVICE       BANNER   ")
	print()
	if not found_open:
		print("     --         --           --            --       ")
	for result in results:
		print(f"{result['port']:<9}   "f"{'OPEN':<9}   "f"{result['service']:<12}  "f"{result['banner']:<12}")
	print()
	if not found_open:
		print("\nNo open ports found in the specified range.")
	print(f"\nTotal OPEN ports : {open_port_count}")
	print(f"\nTime Taken       : {scan_time:.2f} seconds")
	print("======================================")

	if args.output:
		filename = args.output
		with open(filename, "w") as file:
			file.write(f"Target: {target}\n")
			file.write(f"Resolved IP: {target_ip}\n\n")
			file.write("PORT\tSERVICE\tBANNER\n")
			
			for result in results:
				file.write(f"{result['port']}\t{result['service']}\t{result['banner']}\n")
		print("Results saved successfully.")
	
	
if __name__ == "__main__":
	main()
